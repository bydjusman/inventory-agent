import os
from openai import OpenAI

# Set up your OpenAI API key
client = OpenAI(api_key='your_api_key')

# CRUD operations
class CRUDOperations:
    def create(self, data):
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": f"Create a new record with data: {data}"}]
        )
        return response.choices[0].message.content

    def read(self, record_id):
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": f"Retrieve record with ID: {record_id}"}]
        )
        return response.choices[0].message.content

    def update(self, record_id, new_data):
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": f"Update record {record_id} with new data: {new_data}"}]
        )
        return response.choices[0].message.content

    def delete(self, record_id):
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": f"Delete record with ID: {record_id}"}]
        )
        return response.choices[0].message.content

# Example usage
crud = CRUDOperations()

while True:
    print("\nChoose an operation:")
    print("1. Create a new record")
    print("2. Read a record")
    print("3. Update a record")
    print("4. Delete a record")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        name = input("Enter name: ")
        age = input("Enter age: ")
        print(crud.create({"name": name, "age": age}))

    elif choice == '2':
        record_id = input("Enter record ID to read: ")
        print(crud.read(record_id))

    elif choice == '3':
        record_id = input("Enter record ID to update: ")
        new_name = input("Enter new name: ")
        new_age = input("Enter new age: ")
        print(crud.update(record_id, {"name": new_name, "age": new_age}))

    elif choice == '4':
        record_id = input("Enter record ID to delete: ")
        print(crud.delete(record_id))

    elif choice == '5':
        print("Exiting...")
        break

    else:
        print("Invalid choice. Please try again.")
