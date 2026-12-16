class CareRecord:
    created_count = 0

    def __init__(self, beneficiary, service, notes=""):
        self.beneficiary = beneficiary
        self.service = service
        self.notes = notes
        CareRecord.created_count += 1

    @classmethod
    def get_created_count(cls):
        return cls.created_count

    def __str__(self):
        return f"CareRecord({self.beneficiary!r}, {self.service!r})"


if __name__ == "__main__":
    print("Initial count:", CareRecord.get_created_count())

    r1 = CareRecord("Aira", "Health Screening", "Morning schedule")
    r2 = CareRecord("Jomar", "Relief Pack", "Priority household")
    r3 = CareRecord("Tessa", "Counseling", "Follow-up session")

    for rec in (r1, r2, r3):
        print("Created:", rec)

    print("Total CareRecord objects created:", CareRecord.get_created_count())