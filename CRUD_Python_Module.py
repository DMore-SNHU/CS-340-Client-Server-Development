# MongoDB CRUD Module for Grazioso Salvare

from pymongo import MongoClient 
from pymongo.errors import PyMongoError

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # Credentials are provided when the class is instantiated.
        # 
        # Connection Variables 
        # 
        USER = username
        PASS = password
        HOST = '127.0.0.1'
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient(host=HOST, port=PORT, username=USER, password=PASS, authSource='admin')
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 

            
    # Complete this create method to implement the C in CRUD. 
    def create(self, data):
        # Verify that data is a non-empty dictionary
        if not isinstance(data, dict) or not data:
            return False

        try:
            # Insert the document into the animals collection
            result = self.collection.insert_one(data)

            # Return True if the insertion was acknowledged
            return result.acknowledged

        except PyMongoError as error:
            # Handle MongoDB insertion errors
            print(f"Error inserting document: {error}")
            return False

    # Create method to implement the R in CRUD.
    def read(self, query):
        # Verify that the query is a dictionary
        if not isinstance(query, dict):
            return []

        try:
            # Find documents that match the query
            cursor = self.collection.find(query)

            # Convert the MongoDB cursor into a list
            return list(cursor)

        except PyMongoError as error:
            # Handle MongoDB query errors
            print(f"Error reading documents: {error}")
            return []
        
    # Create method to implement the U in CRUD.
    def update(self, query, data):
        # Verify that the query and data are non-empty dictionaries
        if not isinstance(query, dict) or not query:
            return 0

        if not isinstance(data, dict) or not data:
            return 0

        try:
            # Update documents that match the query
            result = self.collection.update_many(
                query, {"$set": data}
            )

            # Return the number of documents modified
            return result.modified_count

        except PyMongoError as error:
            # Handle MongoDB update errors
            print(f"Error updating documents: {error}")
            return 0
        
    # Create method to implement the D in CRUD.
    def delete(self, query):
        # Verify that the query is a non-empty dictionary
        if not isinstance(query, dict) or not query:
            return 0

        try:
            # Delete documents that match the query
            result = self.collection.delete_many(query)

            # Return the number of documents deleted
            return result.deleted_count

        except PyMongoError as error:
            # Handle MongoDB deletion errors
            print(f"Error deleting documents: {error}")
            return 0