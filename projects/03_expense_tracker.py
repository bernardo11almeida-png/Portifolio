"""
Project 3: Personal Expense Tracker
===================================

A personal finance tracker that demonstrates:
- Data structures (lists, dictionaries)
- File I/O with CSV
- Date/time handling
- Data analysis and reporting
- Input validation
"""

import csv
import json
from datetime import datetime, timedelta
from collections import defaultdict
import os

class ExpenseTracker:
    def __init__(self, data_file="expenses.csv"):
        self.data_file = data_file
        self.expenses = []
        self.categories = [
            "Food & Dining", "Transportation", "Shopping", "Entertainment",
            "Bills & Utilities", "Healthcare", "Education", "Travel",
            "Personal Care", "Other"
        ]
        self.load_expenses()
    
    def load_expenses(self):
        """Load expenses from CSV file"""
        if not os.path.exists(self.data_file):
            return
        
        try:
            with open(self.data_file, 'r', newline='') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    # Convert string amount back to float
                    row['amount'] = float(row['amount'])
                    self.expenses.append(row)
        except (FileNotFoundError, ValueError) as e:
            print(f"Error loading expenses: {e}")
    
    def save_expenses(self):
        """Save expenses to CSV file"""
        if not self.expenses:
            return
        
        fieldnames = ['date', 'category', 'description', 'amount']
        
        with open(self.data_file, 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.expenses)
    
    def add_expense(self, amount, category, description, date=None):
        """Add a new expense"""
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        # Validate inputs
        if amount <= 0:
            raise ValueError("Amount must be positive")
        
        if category not in self.categories:
            raise ValueError(f"Category must be one of: {', '.join(self.categories)}")
        
        expense = {
            'date': date,
            'category': category,
            'description': description,
            'amount': round(amount, 2)
        }
        
        self.expenses.append(expense)
        self.save_expenses()
        print(f"💰 Added expense: ${amount:.2f} for {description}")
    
    def get_expenses_by_date_range(self, start_date, end_date):
        """Get expenses within a date range"""
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        
        filtered_expenses = []
        for expense in self.expenses:
            expense_date = datetime.strptime(expense['date'], "%Y-%m-%d")
            if start <= expense_date <= end:
                filtered_expenses.append(expense)
        
        return filtered_expenses
    
    def get_expenses_by_category(self, category):
        """Get all expenses for a specific category"""
        return [exp for exp in self.expenses if exp['category'] == category]
    
    def get_monthly_summary(self, year, month):
        """Get summary for a specific month"""
        month_str = f"{year}-{month:02d}"
        monthly_expenses = [
            exp for exp in self.expenses 
            if exp['date'].startswith(month_str)
        ]
        
        if not monthly_expenses:
            return None
        
        # Calculate totals by category
        category_totals = defaultdict(float)
        total_amount = 0
        
        for expense in monthly_expenses:
            category_totals[expense['category']] += expense['amount']
            total_amount += expense['amount']
        
        return {
            'month': f"{year}-{month:02d}",
            'total_expenses': total_amount,
            'expense_count': len(monthly_expenses),
            'category_breakdown': dict(category_totals),
            'average_per_day': total_amount / 30,  # Approximate
            'expenses': monthly_expenses
        }
    
    def get_category_analysis(self):
        """Analyze spending by category"""
        if not self.expenses:
            return None
        
        category_totals = defaultdict(float)
        category_counts = defaultdict(int)
        total_spent = 0
        
        for expense in self.expenses:
            category_totals[expense['category']] += expense['amount']
            category_counts[expense['category']] += 1
            total_spent += expense['amount']
        
        # Calculate percentages and averages
        analysis = {}
        for category in category_totals:
            total = category_totals[category]
            count = category_counts[category]
            percentage = (total / total_spent) * 100
            average = total / count
            
            analysis[category] = {
                'total': total,
                'count': count,
                'percentage': percentage,
                'average_per_transaction': average
            }
        
        return {
            'total_spent': total_spent,
            'categories': analysis
        }
    
    def get_spending_trends(self, days=30):
        """Analyze spending trends over the last N days"""
        if not self.expenses:
            return None
        
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        # Get expenses in date range
        recent_expenses = []
        for expense in self.expenses:
            expense_date = datetime.strptime(expense['date'], "%Y-%m-%d")
            if start_date <= expense_date <= end_date:
                recent_expenses.append(expense)
        
        if not recent_expenses:
            return None
        
        # Group by day
        daily_totals = defaultdict(float)
        for expense in recent_expenses:
            daily_totals[expense['date']] += expense['amount']
        
        # Calculate statistics
        daily_amounts = list(daily_totals.values())
        total = sum(daily_amounts)
        average_daily = total / len(daily_amounts) if daily_amounts else 0
        max_day = max(daily_totals.items(), key=lambda x: x[1]) if daily_totals else None
        min_day = min(daily_totals.items(), key=lambda x: x[1]) if daily_totals else None
        
        return {
            'period_days': days,
            'total_spent': total,
            'average_daily': average_daily,
            'max_spending_day': max_day,
            'min_spending_day': min_day,
            'daily_breakdown': dict(daily_totals)
        }
    
    def export_report(self, filename="expense_report.json"):
        """Export a comprehensive report"""
        report = {
            'generated_date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'total_expenses': len(self.expenses),
            'category_analysis': self.get_category_analysis(),
            'recent_trends': self.get_spending_trends(30),
            'all_expenses': self.expenses
        }
        
        with open(filename, 'w') as file:
            json.dump(report, file, indent=2, default=str)
        
        print(f"📊 Report exported to {filename}")

def demo_expense_tracker():
    """Demonstrate the expense tracker functionality"""
    print("💳 EXPENSE TRACKER DEMO")
    print("=" * 30)
    
    # Create tracker instance
    tracker = ExpenseTracker("demo_expenses.csv")
    
    # Add sample expenses
    print("\n1. Adding sample expenses...")
    sample_expenses = [
        (25.50, "Food & Dining", "Lunch at restaurant", "2024-01-15"),
        (60.00, "Transportation", "Gas for car", "2024-01-16"),
        (120.00, "Shopping", "Groceries", "2024-01-17"),
        (15.00, "Entertainment", "Movie ticket", "2024-01-18"),
        (80.00, "Bills & Utilities", "Electric bill", "2024-01-19"),
        (45.00, "Food & Dining", "Dinner with friends", "2024-01-20"),
        (30.00, "Personal Care", "Haircut", "2024-01-21"),
        (200.00, "Healthcare", "Doctor visit", "2024-01-22"),
    ]
    
    for amount, category, description, date in sample_expenses:
        tracker.add_expense(amount, category, description, date)
    
    # Show all expenses
    print(f"\n2. Total expenses recorded: {len(tracker.expenses)}")
    print("\nRecent expenses:")
    for expense in tracker.expenses[-5:]:  # Show last 5
        print(f"  {expense['date']}: ${expense['amount']:.2f} - {expense['description']} ({expense['category']})")
    
    # Category analysis
    print("\n3. Category Analysis:")
    print("-" * 25)
    analysis = tracker.get_category_analysis()
    if analysis:
        print(f"Total spent: ${analysis['total_spent']:.2f}")
        print("\nSpending by category:")
        for category, data in analysis['categories'].items():
            print(f"  {category}: ${data['total']:.2f} ({data['percentage']:.1f}%)")
    
    # Monthly summary
    print("\n4. Monthly Summary (January 2024):")
    print("-" * 35)
    monthly = tracker.get_monthly_summary(2024, 1)
    if monthly:
        print(f"Total spent: ${monthly['total_expenses']:.2f}")
        print(f"Number of transactions: {monthly['expense_count']}")
        print(f"Average per day: ${monthly['average_per_day']:.2f}")
        print("\nTop categories:")
        sorted_categories = sorted(
            monthly['category_breakdown'].items(),
            key=lambda x: x[1],
            reverse=True
        )
        for category, amount in sorted_categories[:3]:
            print(f"  {category}: ${amount:.2f}")
    
    # Spending trends
    print("\n5. Spending Trends (Last 30 days):")
    print("-" * 35)
    trends = tracker.get_spending_trends(30)
    if trends:
        print(f"Total spent: ${trends['total_spent']:.2f}")
        print(f"Average daily: ${trends['average_daily']:.2f}")
        if trends['max_spending_day']:
            date, amount = trends['max_spending_day']
            print(f"Highest spending day: {date} (${amount:.2f})")
    
    # Export report
    print("\n6. Exporting comprehensive report...")
    tracker.export_report("demo_expense_report.json")
    
    # Clean up demo files
    for file in ["demo_expenses.csv", "demo_expense_report.json"]:
        if os.path.exists(file):
            os.remove(file)
    print("\n🧹 Cleaned up demo files.")

def budget_tracker_extension():
    """Demonstrate budget tracking extension"""
    print("\n" + "="*50)
    print("📊 BUDGET TRACKER EXTENSION")
    print("="*50)
    
    class BudgetTracker(ExpenseTracker):
        def __init__(self, data_file="expenses.csv", budget_file="budgets.json"):
            super().__init__(data_file)
            self.budget_file = budget_file
            self.budgets = self.load_budgets()
        
        def load_budgets(self):
            """Load budget limits from file"""
            if os.path.exists(self.budget_file):
                with open(self.budget_file, 'r') as file:
                    return json.load(file)
            return {}
        
        def save_budgets(self):
            """Save budget limits to file"""
            with open(self.budget_file, 'w') as file:
                json.dump(self.budgets, file, indent=2)
        
        def set_budget(self, category, monthly_limit):
            """Set monthly budget for a category"""
            self.budgets[category] = monthly_limit
            self.save_budgets()
            print(f"💰 Set budget for {category}: ${monthly_limit:.2f}/month")
        
        def check_budget_status(self, year, month):
            """Check budget status for a given month"""
            monthly_summary = self.get_monthly_summary(year, month)
            if not monthly_summary:
                print("No expenses found for this month.")
                return
            
            print(f"\n📊 Budget Status for {year}-{month:02d}:")
            print("-" * 40)
            
            for category, budget_limit in self.budgets.items():
                spent = monthly_summary['category_breakdown'].get(category, 0)
                remaining = budget_limit - spent
                percentage = (spent / budget_limit) * 100
                
                status = "✅" if remaining >= 0 else "❌"
                print(f"{status} {category}:")
                print(f"    Budget: ${budget_limit:.2f}")
                print(f"    Spent: ${spent:.2f} ({percentage:.1f}%)")
                print(f"    Remaining: ${remaining:.2f}")
                
                if percentage > 90:
                    print("    ⚠️ WARNING: Near budget limit!")
                elif remaining < 0:
                    print("    🚨 ALERT: Budget exceeded!")
                print()
    
    # Demo budget tracking
    budget_tracker = BudgetTracker("demo_budget_expenses.csv", "demo_budgets.json")
    
    # Set some budgets
    print("Setting monthly budgets...")
    budget_tracker.set_budget("Food & Dining", 300.00)
    budget_tracker.set_budget("Transportation", 150.00)
    budget_tracker.set_budget("Entertainment", 100.00)
    budget_tracker.set_budget("Shopping", 200.00)
    
    # Add some expenses
    print("\nAdding expenses...")
    expenses = [
        (85.00, "Food & Dining", "Groceries", "2024-01-15"),
        (120.00, "Food & Dining", "Restaurant meals", "2024-01-20"),
        (95.00, "Food & Dining", "More groceries", "2024-01-25"),
        (60.00, "Transportation", "Gas", "2024-01-16"),
        (45.00, "Entertainment", "Movies", "2024-01-18"),
        (180.00, "Shopping", "Clothes", "2024-01-22"),
    ]
    
    for amount, category, description, date in expenses:
        budget_tracker.add_expense(amount, category, description, date)
    
    # Check budget status
    budget_tracker.check_budget_status(2024, 1)
    
    # Clean up
    for file in ["demo_budget_expenses.csv", "demo_budgets.json"]:
        if os.path.exists(file):
            os.remove(file)

if __name__ == "__main__":
    # Run the main demo
    demo_expense_tracker()
    
    # Show budget tracking extension
    budget_tracker_extension()
    
    print("\n" + "="*60)
    print("💡 This project demonstrates:")
    print("- File I/O with CSV and JSON")
    print("- Date/time manipulation")
    print("- Data analysis and aggregation")
    print("- Object-oriented programming")
    print("- Financial calculations")
    print("\n💰 Try extending this with:")
    print("- Income tracking")
    print("- Investment monitoring")
    print("- Bill reminders")
    print("- Data visualization with charts")