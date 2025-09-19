"""
Personal Expense Tracker
A comprehensive expense tracking system with CSV persistence and data analysis.

Features:
- Add/edit/delete expenses
- Category-based organization
- CSV data persistence
- Trend analysis and visualization
- Summary reports

Author: [Your Name]
Date: [Current Date]
"""

import csv
import os
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
from collections import defaultdict

class ExpenseTracker:
    def __init__(self, csv_file='expenses.csv'):
        self.csv_file = csv_file
        self.expenses = []
        self.categories = ['Food', 'Transport', 'Entertainment', 'Utilities', 'Shopping', 'Other']
        self.load_data()
    
    def load_data(self):
        """Load expenses from CSV file"""
        if not os.path.exists(self.csv_file):
            print("Starting with empty expense list")
            return
        
        try:
            with open(self.csv_file, 'r') as file:
                reader = csv.reader(file)
                next(reader, None)  # Skip headers
                
                for row in reader:
                    if len(row) >= 4:
                        self.expenses.append({
                            'date': row[0],
                            'amount': float(row[1]),
                            'category': row[2],
                            'description': row[3]
                        })
            print(f"Loaded {len(self.expenses)} expenses")
        except Exception as e:
            print(f"Error loading data: {e}")
    
    def save_data(self):
        """Save expenses to CSV file"""
        try:
            with open(self.csv_file, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(['Date', 'Amount', 'Category', 'Description'])
                for expense in self.expenses:
                    writer.writerow([
                        expense['date'],
                        expense['amount'],
                        expense['category'],
                        expense['description']
                    ])
            print("Data saved successfully")
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def add_expense(self, amount, category, description=""):
        """Add a new expense"""
        if category not in self.categories:
            print(f"Invalid category. Choose from: {', '.join(self.categories)}")
            return False
        
        expense = {
            'date': datetime.now().strftime('%Y-%m-%d'),
            'amount': float(amount),
            'category': category,
            'description': description
        }
        
        self.expenses.append(expense)
        self.save_data()
        print(f"Added expense: ${amount} for {category}")
        return True
    
    def generate_report(self):
        """Generate comprehensive expense report"""
        if not self.expenses:
            print("No expenses recorded")
            return
        
        total = sum(exp['amount'] for exp in self.expenses)
        
        # Category breakdown
        category_totals = defaultdict(float)
        for expense in self.expenses:
            category_totals[expense['category']] += expense['amount']
        
        print(f"\n{'='*50}")
        print(f"EXPENSE REPORT")
        print(f"{'='*50}")
        print(f"Total Spending: ${total:.2f}")
        print(f"Number of Transactions: {len(self.expenses)}")
        
        print(f"\nSpending by Category:")
        for category, amount in sorted(category_totals.items(), key=lambda x: x[1], reverse=True):
            percentage = (amount / total) * 100
            print(f"  {category:<15}: ${amount:>8.2f} ({percentage:5.1f}%)")
        
        # Recent expenses
        print(f"\nRecent Expenses (Last 5):")
        recent = self.expenses[-5:] if len(self.expenses) >= 5 else self.expenses
        for exp in reversed(recent):
            print(f"  {exp['date']} | ${exp['amount']:>7.2f} | {exp['category']:<12} | {exp['description']}")
    
    def plot_trends(self):
        """Create spending trend visualization"""
        if not self.expenses:
            print("No data to plot")
            return
        
        # Convert dates and prepare data
        dates = [datetime.strptime(exp['date'], '%Y-%m-%d') for exp in self.expenses]
        amounts = [exp['amount'] for exp in self.expenses]
        
        # Create the plot
        plt.figure(figsize=(12, 8))
        
        # Subplot 1: Daily expenses
        plt.subplot(2, 2, 1)
        plt.scatter(dates, amounts, alpha=0.6, color='blue')
        plt.title('Daily Expenses')
        plt.xlabel('Date')
        plt.ylabel('Amount ($)')
        plt.xticks(rotation=45)
        
        # Subplot 2: Category breakdown
        category_totals = defaultdict(float)
        for expense in self.expenses:
            category_totals[expense['category']] += expense['amount']
        
        plt.subplot(2, 2, 2)
        plt.pie(category_totals.values(), labels=category_totals.keys(), autopct='%1.1f%%')
        plt.title('Spending by Category')
        
        # Subplot 3: Weekly trends (if enough data)
        plt.subplot(2, 1, 2)
        weekly_data = defaultdict(float)
        for expense in self.expenses:
            exp_date = datetime.strptime(expense['date'], '%Y-%m-%d')
            week_start = exp_date - timedelta(days=exp_date.weekday())
            weekly_data[week_start] += expense['amount']
        
        if len(weekly_data) > 1:
            weeks = sorted(weekly_data.keys())
            amounts = [weekly_data[week] for week in weeks]
            plt.bar(weeks, amounts, alpha=0.7, color='green')
            plt.title('Weekly Spending')
            plt.xlabel('Week Starting')
            plt.ylabel('Total Amount ($)')
            plt.xticks(rotation=45)
        
        plt.tight_layout()
        plt.savefig('expense_trends.png', dpi=300, bbox_inches='tight')
        plt.show()
        print("Chart saved as 'expense_trends.png'")

def main():
    """Main interactive loop"""
    tracker = ExpenseTracker()
    
    while True:
        print(f"\n{'='*40}")
        print("PERSONAL EXPENSE TRACKER")
        print(f"{'='*40}")
        print("1. Add Expense")
        print("2. View Report")
        print("3. Show Trends (Chart)")
        print("4. View All Expenses")
        print("5. Exit")
        print(f"{'='*40}")
        
        choice = input("Select option (1-5): ").strip()
        
        try:
            if choice == '1':
                print(f"\nAvailable categories: {', '.join(tracker.categories)}")
                amount = float(input("Enter amount: $"))
                category = input("Enter category: ").strip()
                description = input("Enter description (optional): ").strip()
                tracker.add_expense(amount, category, description)
            
            elif choice == '2':
                tracker.generate_report()
            
            elif choice == '3':
                tracker.plot_trends()
            
            elif choice == '4':
                print(f"\nAll Expenses ({len(tracker.expenses)} total):")
                for i, exp in enumerate(tracker.expenses, 1):
                    print(f"{i:3d}. {exp['date']} | ${exp['amount']:>7.2f} | {exp['category']:<12} | {exp['description']}")
            
            elif choice == '5':
                print("Thank you for using Expense Tracker!")
                break
            
            else:
                print("Invalid choice. Please select 1-5.")
        
        except ValueError as e:
            print(f"Invalid input: {e}")
        except KeyboardInterrupt:
            print("\nExiting...")
            break

if __name__ == "__main__":
    main()