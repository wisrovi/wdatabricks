"""Example demonstrating Forensic Ghost Table Audit Logging in wdatabricks."""

from pydantic import BaseModel
from wdatabricks import WDatabricks, ForensicModel, ConnectionManager


class Account(BaseModel):
    account_id: int
    balance: float


def main():
    print("=== wdatabricks Forensic Audit Log Example ===")

    # Initialize WDatabricks with forensic=True
    cm = ConnectionManager.get_instance()
    db = WDatabricks(connection_manager=cm, forensic=True)

    print("Forensic audit log configuration active on Delta Lake table!")


if __name__ == "__main__":
    main()
