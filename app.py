from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import extract
from werkzeug.security import generate_password_hash, check_password_hash
import calendar
from datetime import date
from datetime import datetime
from sqlalchemy import func



app = Flask(__name__)
app.secret_key = "dev-secret-key"

# MySQL connection (SQLAlchemy ONLY)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Manager@localhost/expense_tracker'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(150), unique=True)
    password = db.Column(db.String(255))

# Transaction model
class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_email = db.Column(db.String(150))
    type = db.Column(db.String(20))  # income / expense
    category = db.Column(db.String(50))
    description = db.Column(db.String(255))
    amount = db.Column(db.Float)
    created_at = db.Column(db.Date, default=date.today)

#budget model
class Budget(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_email = db.Column(db.String(150))
    category = db.Column(db.String(50))  # NULL = Monthly
    month = db.Column(db.Integer)
    year = db.Column(db.Integer)
    amount = db.Column(db.Float)

#notification model
class Notification(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_email = db.Column(db.String(150))
    message = db.Column(db.String(255))
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

#saving model
class SavingsGoal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_email = db.Column(db.String(150), unique=True)
    target_amount = db.Column(db.Float)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)



# Create tables
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return redirect(url_for('login'))

# Register
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = generate_password_hash(request.form['password'])

        if User.query.filter_by(email=email).first():
            flash("Email already exists")
            return redirect(url_for('register'))

        user = User(name=name, email=email, password=password)
        db.session.add(user)
        db.session.commit()

        flash("Registration successful. Please login.")
        return redirect(url_for('login'))

    return render_template('register.html')

# Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):
            session['user'] = email
            return redirect(url_for('dashboard'))

        flash("Invalid email or password")
        return redirect(url_for('login'))

    return render_template('login.html')

# Dashboard
@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))

    user = session['user']
    notifications = Notification.query.filter_by(
    user_email=user,
    is_read=False
    ).order_by(Notification.created_at.desc()).all()

    today = date.today()
    query = request.args.get('q')  # 🔍 search text

    start_date = date(today.year, today.month, 1)
    end_date = date(today.year + 1, 1, 1) if today.month == 12 else date(today.year, today.month + 1, 1)

    transactions_query = Transaction.query.filter(
        Transaction.user_email == user,
        Transaction.created_at >= start_date,
        Transaction.created_at < end_date
    )

    # 🔍 APPLY SEARCH FILTER
    if query:
        filters = [
            Transaction.description.ilike(f"%{query}%"),
            Transaction.category.ilike(f"%{query}%"),
            Transaction.type.ilike(f"%{query}%")
        ]

        if query.replace('.', '', 1).isdigit():
            filters.append(Transaction.amount == float(query))

        transactions_query = transactions_query.filter(db.or_(*filters))
    transactions = (
        transactions_query
        .order_by(Transaction.created_at.desc())
        .limit(10)
        .all()
        )



    monthly_expense = db.session.query(func.sum(Transaction.amount)).filter(
        Transaction.user_email == user,
        Transaction.type == 'expense',
        extract('month', Transaction.created_at) == today.month,
        extract('year', Transaction.created_at) == today.year
    ).scalar() or 0

    monthly_income = db.session.query(func.sum(Transaction.amount)).filter(
        Transaction.user_email == user,
        Transaction.type == 'income',
        extract('month', Transaction.created_at) == today.month,
        extract('year', Transaction.created_at) == today.year
    ).scalar() or 0


    monthly_budget = db.session.query(db.func.sum(Budget.amount)).filter(
        Budget.user_email == user,
        Budget.month == today.month,
        Budget.year == today.year,
        Budget.category != None
    ).scalar() or 0

    budget_left = monthly_budget - monthly_expense
    if budget_left < 0:
        exists = Notification.query.filter_by(
            user_email=user,
            message="⚠️ You have exceeded your monthly budget",
            is_read=False
        ).first()

        if not exists:
            db.session.add(Notification(
                user_email=user,
                message="⚠️ You have exceeded your monthly budget"
            ))
            db.session.commit()

    balance = monthly_income - monthly_expense

    monthly_trend = (
        db.session.query(
            extract('month', Transaction.created_at).label('month'),
            extract('year', Transaction.created_at).label('year'),
            func.sum(Transaction.amount).label('total')
        )
        .filter(
            Transaction.user_email == user,
            Transaction.type == 'expense'
        )
        .group_by('year', 'month')
        .order_by('year', 'month')
        .all()
    )

    trend_labels = [
        f"{calendar.month_abbr[int(row.month)]} {int(row.year)}"
        for row in monthly_trend
    ]

    trend_values = [float(row.total) for row in monthly_trend]

    avg_expense = round(
        sum(trend_values) / len(trend_values), 2
    ) if trend_values else 0

    best_index = trend_values.index(min(trend_values)) if trend_values else 0
    best_month = trend_labels[best_index] if trend_labels else "N/A"

    category_chart = (
        db.session.query(
            Transaction.category,
            func.sum(Transaction.amount)
        )
        .filter(
            Transaction.user_email == user,
            Transaction.type == 'expense'
        )
        .group_by(Transaction.category)
        .all()
    )

    category_labels = [row[0] for row in category_chart]
    category_values = [float(row[1]) for row in category_chart]


    return render_template(
        'dashboard.html',
        user=user,
        transactions=transactions,
        expense=monthly_expense,
        income=monthly_income,
        balance=balance,
        budget_left=budget_left,
        trend_labels=trend_labels,
        trend_values=trend_values,
        avg_expense=avg_expense,
        best_month=best_month,
        category_labels=category_labels,
        category_values=category_values,
        notifications=notifications
    )





#Add transactions
from datetime import date
from sqlalchemy import func, extract

@app.route('/add-transaction', methods=['POST'])
def add_transaction():
    if 'user' not in session:
        return redirect(url_for('login'))

    user = session['user']
    today = date.today()

    tx = Transaction(
        user_email=user,
        type=request.form['type'],
        category=request.form['category'],
        description=request.form['description'],
        amount=float(request.form['amount'])
    )

    db.session.add(tx)

    # 🔔 Basic notification (already working)
    if tx.type == 'expense':
        message = f"Expense of ₹{tx.amount} added"
    else:
        message = f"Income of ₹{tx.amount} credited"

    db.session.add(Notification(
        user_email=user,
        message=message
    ))

    # =====================================
    # ⚠️ 80% CATEGORY BUDGET ALERT (NEW)
    # =====================================
    if tx.type == 'expense' and tx.category:

        # 1️⃣ Get category budget for current month
        category_budget = db.session.query(func.sum(Budget.amount)).filter(
            Budget.user_email == user,
            Budget.category == tx.category,
            Budget.month == today.month,
            Budget.year == today.year
        ).scalar() or 0

        if category_budget > 0:

            # 2️⃣ Total spent in this category this month
            category_spent = db.session.query(func.sum(Transaction.amount)).filter(
                Transaction.user_email == user,
                Transaction.type == 'expense',
                Transaction.category == tx.category,
                extract('month', Transaction.created_at) == today.month,
                extract('year', Transaction.created_at) == today.year
            ).scalar() or 0

            usage_percent = (category_spent / category_budget) * 100

            # 3️⃣ Prevent duplicate alerts
            alert_message = f"⚠️ {tx.category} budget crossed 80%"

            already_alerted = Notification.query.filter_by(
                user_email=user,
                message=alert_message,
                is_read=False
            ).first()

            # 4️⃣ Trigger alert
            if usage_percent >= 80 and not already_alerted:
                db.session.add(Notification(
                    user_email=user,
                    message=alert_message
                ))

    # ✅ Commit everything once
    db.session.commit()

    return redirect(url_for('dashboard'))


#expenses
@app.route('/expenses')
def expenses_dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))

    user = session['user']
    today = date.today()

    # 🔹 GET filter values
    category = request.args.get('category')
    month = request.args.get('month')  # format: YYYY-MM

    # 🔹 Base query
    query = Transaction.query.filter(
        Transaction.user_email == user,
        Transaction.type == 'expense'
    )

    # 🔹 Apply category filter
    if category:
        query = query.filter(Transaction.category == category)

    # 🔹 Apply month filter
    if month:
        year, month_num = map(int, month.split('-'))
        query = query.filter(
            extract('month', Transaction.created_at) == month_num,
            extract('year', Transaction.created_at) == year
        )

    expenses = query.order_by(Transaction.created_at.desc()).all()

    # 🔹 This month expense (for cards)
    this_month_expense = db.session.query(func.sum(Transaction.amount)).filter(
        Transaction.user_email == user,
        Transaction.type == 'expense',
        extract('month', Transaction.created_at) == today.month,
        extract('year', Transaction.created_at) == today.year
    ).scalar() or 0

    # 🔹 Today's expense
    today_expense = db.session.query(func.sum(Transaction.amount)).filter(
        Transaction.user_email == user,
        Transaction.type == 'expense',
        Transaction.created_at == today
    ).scalar() or 0

    # 🔹 Top category (current month)
    top_category_row = db.session.query(
        Transaction.category,
        func.sum(Transaction.amount)
    ).filter(
        Transaction.user_email == user,
        Transaction.type == 'expense',
        extract('month', Transaction.created_at) == today.month,
        extract('year', Transaction.created_at) == today.year
    ).group_by(Transaction.category).order_by(
        func.sum(Transaction.amount).desc()
    ).first()

    top_category = top_category_row[0] if top_category_row else "N/A"

    # 🔹 Avg / day
    avg_expense = round(this_month_expense / today.day, 2) if today.day else 0

    return render_template(
        'expenses.html',
        user=user,
        expenses=expenses,
        total_expense=this_month_expense,
        today_expense=today_expense,
        top_category=top_category,
        avg_expense=avg_expense,
        selected_category=category,
        selected_month=month
    )



#delete transaction
@app.route('/delete-transaction/<int:id>')
def delete_transaction(id):
    if 'user' not in session:
        return redirect(url_for('login'))

    tx = Transaction.query.get_or_404(id)

    # security check
    if tx.user_email != session['user']:
        return redirect(url_for('dashboard'))

    db.session.delete(tx)
    db.session.commit()

    return redirect(request.referrer or url_for('dashboard'))

#income
@app.route('/income')
def income_dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))

    user = session['user']
    today = date.today()

    # 🔹 GET filter values
    source = request.args.get('description')   # Salary / Bonus etc
    month = request.args.get('month')           # YYYY-MM

    # 🔹 Base query (income only)
    query = Transaction.query.filter(
        Transaction.user_email == user,
        Transaction.type == 'income'
    )

    # 🔹 Apply source filter
    if source:
        query = query.filter(Transaction.description == source)

    # 🔹 Apply month filter
    if month:
        year, month_num = map(int, month.split('-'))
        query = query.filter(
            extract('month', Transaction.created_at) == month_num,
            extract('year', Transaction.created_at) == year
        )

    # 🔹 Income list for table
    incomes = query.order_by(Transaction.created_at.desc()).all()

    # -----------------------------
    # DASHBOARD CARDS (Current month)
    # -----------------------------
    current_month = today.month
    current_year = today.year

    monthly_income = db.session.query(func.sum(Transaction.amount)).filter(
        Transaction.user_email == user,
        Transaction.type == 'income',
        extract('month', Transaction.created_at) == current_month,
        extract('year', Transaction.created_at) == current_year
    ).scalar() or 0

    # -----------------------------
    # Last month income
    # -----------------------------
    if current_month == 1:
        last_month = 12
        last_year = current_year - 1
    else:
        last_month = current_month - 1
        last_year = current_year

    last_month_income = db.session.query(func.sum(Transaction.amount)).filter(
        Transaction.user_email == user,
        Transaction.type == 'income',
        extract('month', Transaction.created_at) == last_month,
        extract('year', Transaction.created_at) == last_year
    ).scalar() or 0

    # -----------------------------
    # Top income source (current month)
    # -----------------------------
    top_source_row = db.session.query(
        Transaction.description,
        func.sum(Transaction.amount)
    ).filter(
        Transaction.user_email == user,
        Transaction.type == 'income',
        extract('month', Transaction.created_at) == current_month,
        extract('year', Transaction.created_at) == current_year
    ).group_by(Transaction.description).order_by(
        func.sum(Transaction.amount).desc()
    ).first()

    top_source = top_source_row[0] if top_source_row else "N/A"

    return render_template(
        'income.html',
        user=user,
        incomes=incomes,
        monthly_income=monthly_income,
        last_month_income=last_month_income,
        top_source=top_source,
        selected_source=source,
        selected_month=month
    )


#budget
@app.route('/budget', methods=['GET', 'POST'])
def budget_dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))

    user = session['user']
    today = date.today()

    # =============================
    # POST → SAVE BUDGET
    # =============================
    if request.method == 'POST':
        amount = float(request.form['amount'])
        category = request.form.get('category')
        month = today.month
        year = today.year

        # ❌ Prevent editing past/future months
        if month != today.month or year != today.year:
            flash("You can only set budget for the current month")
            return redirect(url_for('budget_dashboard'))

        budget = Budget.query.filter_by(
            user_email=user,
            month=month,
            year=year,
            category=category if category else None
        ).first()

        if budget:
            budget.amount = amount
        else:
            db.session.add(Budget(
                user_email=user,
                category=category if category else None,
                month=month,
                year=year,
                amount=amount
            ))

        db.session.commit()
        return redirect(url_for('budget_dashboard', month=month, year=year))

    # =============================
    # GET → DISPLAY BUDGET
    # =============================

    # 🔹 STEP 1: selected month & year
    selected_month = int(request.args.get('month', today.month))
    selected_year = int(request.args.get('year', today.year))

    # 🔹 STEP 2: ADD YOUR CODE EXACTLY HERE ✅
    spent = db.session.query(
        db.func.sum(Transaction.amount)
    ).filter(
        Transaction.user_email == user,
        Transaction.type == 'expense',
        extract('month', Transaction.created_at) == selected_month,
        extract('year', Transaction.created_at) == selected_year
    ).scalar() or 0

    # 🔹 Monthly budget = sum of category budgets
    monthly_budget = db.session.query(
        db.func.sum(Budget.amount)
    ).filter(
        Budget.user_email == user,
        Budget.month == selected_month,
        Budget.year == selected_year,
        Budget.category != None
    ).scalar() or 0

    remaining = monthly_budget - spent

    # 🔹 Category-wise budgets
    category_budgets = Budget.query.filter(
        Budget.user_email == user,
        Budget.month == selected_month,
        Budget.year == selected_year,
        Budget.category != None
    ).all()

    category_data = []
    for b in category_budgets:
        spent_category = db.session.query(
            db.func.sum(Transaction.amount)
        ).filter(
            Transaction.user_email == user,
            Transaction.type == 'expense',
            Transaction.category == b.category,
            extract('month', Transaction.created_at) == selected_month,
            extract('year', Transaction.created_at) == selected_year
        ).scalar() or 0

        category_data.append({
            'category': b.category,
            'budget': b.amount,
            'spent': spent_category,
            'remaining': b.amount - spent_category
        })
    month_name = calendar.month_name[selected_month]
    month_names = list(calendar.month_name)[1:]

    current_month = today.month
    current_year = today.year
    current_month_name = calendar.month_name[current_month]

    return render_template(
        'budget.html',
        user=user,
        budget=monthly_budget,
        spent=spent,
        remaining=remaining,
        month=month_name,
        category_data=category_data,
        selected_month=selected_month,
        selected_year=selected_year,
        month_names=month_names,
        current_month_name=current_month_name,
        current_year=current_year
        
    )

@app.route('/notifications/read')
def mark_notifications_read():
    if 'user' not in session:
        return redirect(url_for('login'))

    Notification.query.filter_by(
        user_email=session['user'],
        is_read=False
    ).update({'is_read': True})

    db.session.commit()
    return redirect(url_for('dashboard'))



@app.route('/savings', methods=['GET', 'POST'])
def savings_dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))

    user = session['user']
    today = date.today()

    # ============================
    # SAVE / UPDATE GOAL (POST)
    # ============================
    if request.method == 'POST':
        new_goal = float(request.form['savings_goal'])

        goal = SavingsGoal.query.filter_by(user_email=user).first()
        if goal:
            goal.target_amount = new_goal
        else:
            db.session.add(SavingsGoal(
                user_email=user,
                target_amount=new_goal
            ))

        db.session.commit()
        return redirect(url_for('savings_dashboard'))

    # ============================
    # FETCH SAVINGS GOAL (GET)
    # ============================
    goal = SavingsGoal.query.filter_by(user_email=user).first()
    savings_goal = goal.target_amount if goal else 100000

    # ============================
    # FETCH BUDGETS TILL DATE
    # ============================
    budgets = db.session.query(
        Budget.year,
        Budget.month,
        func.sum(Budget.amount).label('budget')
    ).filter(
        Budget.user_email == user,
        (Budget.year < today.year) |
        ((Budget.year == today.year) & (Budget.month <= today.month)),
        Budget.category != None
    ).group_by(Budget.year, Budget.month).order_by(
        Budget.year, Budget.month
    ).all()

    savings_data = []
    total_savings = 0
    successful_months = 0

    chart_labels = []
    chart_savings = []
    chart_budget = []
    chart_expense = []

    for b in budgets:
        spent = db.session.query(func.sum(Transaction.amount)).filter(
            Transaction.user_email == user,
            Transaction.type == 'expense',
            extract('month', Transaction.created_at) == b.month,
            extract('year', Transaction.created_at) == b.year
        ).scalar() or 0

        saving = b.budget - spent

        if saving > 0:
            total_savings += saving
            successful_months += 1

        month_label = f"{calendar.month_abbr[b.month]} {b.year}"

        savings_data.append({
            'month': calendar.month_name[b.month],
            'year': b.year,
            'budget': b.budget,
            'spent': spent,
            'saving': saving
        })

        chart_labels.append(month_label)
        chart_budget.append(float(b.budget))
        chart_expense.append(float(spent))
        chart_savings.append(float(max(saving, 0)))

    # ============================
    # ANALYTICS
    # ============================
    avg_saving = round(
        total_savings / successful_months, 2
    ) if successful_months else 0

    best = max(
        savings_data,
        key=lambda x: x['saving'],
        default={'month': 'N/A', 'year': ''}
    )
    best_month = f"{best['month']} {best['year']}"

    # ============================
    # GOAL PROGRESS
    # ============================
    goal_percent = round(
        (total_savings / savings_goal) * 100, 2
    ) if savings_goal else 0
    

    return render_template(
        'savings.html',
        user=user,
        total_savings=total_savings,
        best_month=best_month,
        avg_saving=avg_saving,
        successful_months=successful_months,
        savings_goal=savings_goal,
        goal_percent=goal_percent,
        savings_data=savings_data,
        chart_labels=chart_labels,
        chart_savings=chart_savings,
        chart_budget=chart_budget,
        chart_expense=chart_expense
    )






# Logout
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
