import os
import pandas as pd
from utils import save_to_csv

def test_save_to_csv_append():
    dummy_file = "test_offers.csv"
    if os.path.exists(dummy_file):
        os.remove(dummy_file)

    try:
        # Create a dummy CSV file
        initial_offers = [{"title": "Initial Job", "company": "Initial Corp", "location": "Remote", "url": "http://initial.com"}]
        save_to_csv(initial_offers, dummy_file)

        # Append new offers
        new_offers = [{"title": "New Job", "company": "New Corp", "location": "Remote", "url": "http://new.com"}]
        save_to_csv(new_offers, dummy_file)

        # Verify that the new data is appended
        df = pd.read_csv(dummy_file)
        assert len(df) == 2, "The new offer should be appended, not overwrite the file."
    finally:
        # Clean up the dummy file
        if os.path.exists(dummy_file):
            os.remove(dummy_file)
