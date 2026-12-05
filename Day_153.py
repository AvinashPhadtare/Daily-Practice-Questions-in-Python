# ========================= Question =========================
# You are given a dictionary containing member registration data.
#
# Your task is to build a MemberValidator class that validates
# all the registration details according to the given rules.
#
# The registration data contains:
#
# {
#     "name": "Avinash Sharma",
#     "email": "avinash@gnait.com",
#     "phone": "9876543210",
#     "age": 22,
#     "plan": "premium",
#     "emergency_contact": "9876543211"
# }
#
# Validation Rules:
#
# 1. Name:
#    - Must contain at least 2 words.
#    - Must contain only letters and spaces.
#    - Must be between 3 and 50 characters long.
#
# 2. Email:
#    - Must contain an '@' symbol.
#    - Must contain a dot (.) after the '@' symbol.
#
# 3. Phone:
#    - Must contain exactly 10 digits.
#    - Must start with 6, 7, 8, or 9 (Indian mobile number).
#
# 4. Age:
#    - Must be between 16 and 80 (inclusive).
#
# 5. Plan:
#    - Must be one of the following:
#      "basic", "premium", "vip".
#
# 6. Emergency Contact:
#    - Must contain exactly 10 digits.
#    - Must start with 6, 7, 8, or 9.
#    - Must be different from the member's phone number.
#
# Requirements:
#
# - Create a class named MemberValidator.
# - Pass the registration dictionary through the constructor.
# - Create separate validation methods for each field.
# - Collect ALL validation errors in a list.
# - Do not stop validation after finding the first error.
# - If a field is valid, do not add an error for that field.
#
# Return:
#
# Return a ValidationResults object containing:
#
# ValidationResults(
#     is_valid = bool,
#     errors = list_of_error_messages
# )
#
# ============================================================


# ========================= Solution =========================
class ValidationResults:
    def __init__(self, is_valid, errors):
        self.is_valid = is_valid
        self.errors = errors


class MemberValidator:
    def __init__(self, data):
        self.data = data
        self.errors = []
        self.plan = ["basic", "premium", "vip"]

    def validate_name(self):
        name = self.data.get("name", "")

        if not isinstance(name, str):
            self.errors.append("Name must be a string.")
            return

        if not (3 <= len(name) <= 50):
            self.errors.append("Name must be between 3 and 50 characters.")

        if not all(x.isalpha() or x.isspace() for x in name):
            self.errors.append("Name must contain only letters and spaces.")

        if len(name.split()) < 2:
            self.errors.append("Name must contain at least 2 words.")

    def validate_email(self):
        email = self.data.get("email", "")

        if not isinstance(email, str):
            self.errors.append("Email must be a string.")
            return

        if "@" not in email:
            self.errors.append("Email must contain @")

        elif "." not in email.split("@", 1)[1]:
            self.errors.append("Email must contain a dot after @")

    def validate_phone(self):
        phone = self.data.get("phone", "")

        if not isinstance(phone, str) or len(phone) != 10 or not phone.isdigit():
            self.errors.append("Phone number must contain exactly 10 digits.")

        elif phone[0] not in "6789":
            self.errors.append("Phone number must start with 6/7/8/9.")

    def validate_age(self):
        age = self.data.get("age")

        if not isinstance(age, int) or isinstance(age, bool) or not (16 <= age <= 80):
            self.errors.append("Age must be between 16 and 80.")

    def validate_plan(self):
        plan = self.data.get("plan", "")

        if plan not in self.plan:
            self.errors.append("Plan must be basic, premium, or vip.")

    def validate_emergency_contact(self):
        emergency_contact = self.data.get("emergency_contact", "")
        phone = self.data.get("phone", "")

        if (not isinstance(emergency_contact, str)
                or len(emergency_contact) != 10
                or not emergency_contact.isdigit()):

            self.errors.append(
                "Emergency contact must contain exactly 10 digits."
            )

        elif emergency_contact[0] not in "6789":
            self.errors.append(
                "Emergency contact must start with 6/7/8/9."
            )


    def validate(self):
        self.errors = []

        self.validate_name()
        self.validate_email()
        self.validate_phone()
        self.validate_age()
        self.validate_plan()
        self.validate_emergency_contact()

        is_valid = len(self.errors) == 0

        return ValidationResults(
            is_valid=is_valid,
            errors=self.errors
        )


# Testing

data = {
    "name": "Avinash Sharma",
    "email": "avinash@gnait.com",
    "phone": "9876543210",
    "age": 22,
    "plan": "premium",
    "emergency_contact": "9876543211"
}

validator = MemberValidator(data)
result = validator.validate()

print("Valid:", result.is_valid)
print("Errors:", result.errors)
