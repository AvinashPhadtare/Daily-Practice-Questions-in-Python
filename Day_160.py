# ========================= Question =========================

# Build a CLI Tool for a Gym API using argparse.
#
# You need to create a command-line interface (CLI) tool that
# allows users to manage gym members, payments, and statistics.
#
# Your CLI should accept different commands and arguments using
# Python's argparse module.
#
# Commands:
#
# 1. Members List:
#
#    Display the list of all registered gym members.
#
#    Command:
#    python gym_cli.py members list
#
# 2. Members Add:
#
#    Add a new gym member with the provided registration details.
#
#    Arguments:
#    --name : Member's name
#    --plan : Membership plan
#    --age  : Member's age
#
#    Command:
#    python gym_cli.py members add --name "Avinash" --plan premium --age 22
#
# 3. Members Delete:
#
#    Delete a gym member using their unique ID.
#
#    Arguments:
#    --id : Member ID
#
#    Command:
#    python gym_cli.py members delete --id 1
#
# 4. Payments Report:
#
#    Generate a payment report for the specified month.
#
#    Arguments:
#    --month : Month for which the payment report is required
#
#    Command:
#    python gym_cli.py payments report --month Jan
#
# 5. Stats Summary:
#
#    Display a summary of gym statistics.
#
#    Command:
#    python gym_cli.py stats summary
#
# Requirements:
#
# - Use Python's argparse module to build the CLI.
# - Create separate commands and subcommands.
# - Use argparse subparsers to handle different commands.
# - Support the required arguments for each command.
# - Make sure required arguments are properly validated.
# - Store all data in a JSON file.
# - You can use your SafeJSONStore class from Q37 or a simple
#   dictionary-based implementation.
# - No real database is required.
# - Make sure member data is saved and loaded from JSON storage.
# - Implement the functionality for all five commands.
#
# Expected Functionality:
#
# 1. members list:
#    Display all stored gym members.
#
# 2. members add:
#    Accept member details and save the new member.
#
# 3. members delete:
#    Find the member using their ID and delete the record.
#
# 4. payments report:
#    Display the payment report for the requested month.
#
# 5. stats summary:
#    Display a summary of available gym statistics.
#
# Important:
#
# Your CLI should work using commands entered in the terminal,
# not just by calling Python functions directly.
#
# Demonstrate that all commands work correctly.
#
# Mental Model:
#
# A CLI tool follows this workflow:
#
# Parse Arguments → Validate Input → Execute Command → Output
#
# Think of your CLI as an API:
#
# - Commands are your endpoints.
# - Arguments are your request parameters.
# - Validation ensures correct input.
# - Execution performs the requested operation.
# - Output displays the result.
#
# The main objective is to design a clean and reusable CLI
# interface that manages gym operations using argparse and
# JSON file storage.
#
# ============================================================

# =========================== Solution =================================
import argparse
import json
import os


# =========================== JSON STORAGE =================================
FILE_NAME = "gym_data.json"


def load_data():
    """Load data from JSON file."""

    if not os.path.exists(FILE_NAME):
        return {
            "members": [],
            "payments": [
                {
                    "member_id": 1,
                    "month": "Jan",
                    "amount": 1500
                },
                {
                    "member_id": 2,
                    "month": "Jan",
                    "amount": 1000
                },
                {
                    "member_id": 3,
                    "month": "Feb",
                    "amount": 1500
                }
            ]
        }

    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_data(data):
    """Save data to JSON file."""

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)



# ========================= MEMBERS ===================================
class Members:

    def __init__(self, data):
        self.data = data

    def members_list(self):

        if not self.data["members"]:
            return "No members found."

        return [
            {
                "ID": member["id"],
                "Name": member["name"],
                "Age": member["age"],
                "Plan": member["plan"]
            }
            for member in self.data["members"]
        ]

    def add_member(self, name, age, plan):

        if self.data["members"]:
            new_id = max(
                member["id"]
                for member in self.data["members"]
            ) + 1
        else:
            new_id = 1

        member = {
            "id": new_id,
            "name": name,
            "age": age,
            "plan": plan.capitalize()
        }

        self.data["members"].append(member)

        save_data(self.data)

        return f"Member {new_id} added successfully."

    def remove_member(self, member_id):

        for member in self.data["members"]:

            if member["id"] == member_id:

                self.data["members"].remove(member)

                save_data(self.data)

                return f"Member {member_id} deleted successfully."

        return f"Member {member_id} not found."



# ========================== PAYMENTS ==================================
class Payments:

    def __init__(self, data):
        self.data = data

    def payment_report(self, month):

        report = [
            payment
            for payment in self.data["payments"]
            if payment["month"].lower() == month.lower()
        ]

        if not report:
            return f"No payments found for {month}."

        total = sum(
            payment["amount"]
            for payment in report
        )

        return {
            "Month": month,
            "Transactions": len(report),
            "Total Payments": total,
            "Payments": report
        }



# ========================== STATS ==================================
class Stats:

    def __init__(self, data):
        self.data = data

    def summary(self):

        members = self.data["members"]
        payments = self.data["payments"]

        total_members = len(members)

        basic_members = sum(
            1
            for member in members
            if member["plan"].lower() == "basic"
        )

        premium_members = sum(
            1
            for member in members
            if member["plan"].lower() == "premium"
        )

        total_payments = sum(
            payment["amount"]
            for payment in payments
        )

        average_age = (
            sum(member["age"] for member in members)
            / total_members
            if total_members > 0
            else 0
        )

        return {
            "Total Members": total_members,
            "Basic Plan Members": basic_members,
            "Premium Plan Members": premium_members,
            "Total Payments": total_payments,
            "Average Age": round(average_age, 2)
        }



# ========================== ARGPARSE==================================
parser = argparse.ArgumentParser(
    description="Gym Management CLI"
)

# Main commands
subparsers = parser.add_subparsers(
    dest="command"
)



# =========================== MEMBERS COMMAND =================================
members_parser = subparsers.add_parser(
    "members",
    help="Manage gym members"
)

member_subparsers = members_parser.add_subparsers(
    dest="member_command"
)


# members list
member_subparsers.add_parser(
    "list",
    help="List all members"
)


# members add
add_parser = member_subparsers.add_parser(
    "add",
    help="Add a new member"
)

add_parser.add_argument(
    "--name",
    required=True,
    help="Member name"
)

add_parser.add_argument(
    "--age",
    type=int,
    required=True,
    help="Member age"
)

add_parser.add_argument(
    "--plan",
    choices=["basic", "premium"],
    required=True,
    help="Membership plan"
)


# members delete
delete_parser = member_subparsers.add_parser(
    "delete",
    help="Delete a member"
)

delete_parser.add_argument(
    "--id",
    type=int,
    required=True,
    help="Member ID"
)



# ========================== PAYMENTS COMMAND ==================================
payments_parser = subparsers.add_parser(
    "payments",
    help="Manage payments"
)

payment_subparsers = payments_parser.add_subparsers(
    dest="payment_command"
)


# payments report
report_parser = payment_subparsers.add_parser(
    "report",
    help="Generate payment report"
)

report_parser.add_argument(
    "--month",
    required=True,
    help="Payment month"
)



# ========================== STATS COMMAND ==================================
stats_parser = subparsers.add_parser(
    "stats",
    help="Show gym statistics"
)

stats_subparsers = stats_parser.add_subparsers(
    dest="stats_command"
)


# stats summary
stats_subparsers.add_parser(
    "summary",
    help="Show gym summary"
)


# ========================== PARSE ARGUMENTS ==================================
args = parser.parse_args()


# ========================= LOAD DATA ===================================
data = load_data()

members = Members(data)
payments = Payments(data)
stats = Stats(data)


# ========================== EXECUTE COMMANDS ==================================
if args.command == "members":

    if args.member_command == "list":

        result = members.members_list()

        if isinstance(result, str):
            print(result)
        else:
            for member in result:
                print(
                    f"ID: {member['ID']} | "
                    f"Name: {member['Name']} | "
                    f"Age: {member['Age']} | "
                    f"Plan: {member['Plan']}"
                )

    elif args.member_command == "add":

        if args.age <= 0:
            print("Error: Age must be greater than 0.")
        else:
            result = members.add_member(
                args.name,
                args.age,
                args.plan
            )

            print(result)

    elif args.member_command == "delete":

        result = members.remove_member(args.id)

        print(result)

    else:
        members_parser.print_help()


elif args.command == "payments":

    if args.payment_command == "report":

        result = payments.payment_report(args.month)

        if isinstance(result, str):
            print(result)

        else:
            print(f"\nPayment Report: {result['Month']}")
            print("-" * 30)
            print(f"Transactions: {result['Transactions']}")
            print(f"Total Payments: ₹{result['Total Payments']}")

            print("\nPayment Details:")

            for payment in result["Payments"]:
                print(
                    f"Member ID: {payment['member_id']} | "
                    f"Amount: ₹{payment['amount']}"
                )

    else:
        payments_parser.print_help()


elif args.command == "stats":

    if args.stats_command == "summary":

        result = stats.summary()

        print("\nGYM STATISTICS")
        print("-" * 30)

        for key, value in result.items():
            print(f"{key}: {value}")

    else:
        stats_parser.print_help()


else:
    parser.print_help()
