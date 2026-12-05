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
