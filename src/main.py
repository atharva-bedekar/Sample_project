from src.code import process_data

def main():
    print("Starting the dummy application...")
    success = process_data()
    if success:
        print("Dummy process completed successfully.")
    else:
        print("Dummy process failed.")

if __name__ == "__main__":
    main()
