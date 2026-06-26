import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from app.config import MONGODB_URL
from app.utils.auth_helpers import get_password_hash
from bson import ObjectId

async def seed_database():
    print(f"Connecting to MongoDB at: {MONGODB_URL}...")
    client = AsyncIOMotorClient(MONGODB_URL)
    db = client.get_database("drive_xpert")
    
    # Clear existing data
    await db.get_collection("users").drop()
    await db.get_collection("drivers").drop()
    await db.get_collection("bookings").drop()
    await db.get_collection("reviews").drop()
    print("Cleared existing collections.")
    
    # 1. Add Admin
    admin_id = ObjectId()
    admin_user = {
        "_id": admin_id,
        "name": "Drive Xpert Admin",
        "email": "admin@drivexpert.com",
        "phone": "9876543210",
        "password": get_password_hash("admin123"),
        "role": "admin",
        "blocked": False
    }
    
    # 2. Add Customer
    customer_id = ObjectId()
    customer_user = {
        "_id": customer_id,
        "name": "Alice Johnson",
        "email": "customer@drivexpert.com",
        "phone": "9876543222",
        "password": get_password_hash("password123"),
        "role": "customer",
        "blocked": False
    }
    
    # 3. Add Verified Driver 1
    driver1_id = ObjectId()
    driver1_user = {
        "_id": driver1_id,
        "name": "David Miller",
        "email": "driver@drivexpert.com",
        "phone": "9876543233",
        "password": get_password_hash("password123"),
        "role": "driver",
        "blocked": False
    }
    driver1_profile = {
        "_id": driver1_id,
        "name": "David Miller",
        "email": "driver@drivexpert.com",
        "phone": "9876543233",
        "address": "M.G. Road, Bengaluru, Karnataka, India",
        "license_number": "DL-KA01-88902",
        "years_of_experience": 8,
        "vehicle_types_driven": ["Sedan", "SUV", "Manual"],
        "rate_per_hour": 18.0,
        "profile_photo": None,
        "driving_license_doc": None,
        "rating": 4.8,
        "num_reviews": 12,
        "verified": True,
        "available": True,
        "location": {
            "type": "Point",
            "coordinates": [77.5908, 12.9796] # M.G. Road, Bengaluru
        }
    }

    # 4. Add Verified Driver 2 (Premium Rate)
    driver2_id = ObjectId()
    driver2_user = {
        "_id": driver2_id,
        "name": "Sarah Smith",
        "email": "sarah@drivexpert.com",
        "phone": "9876543244",
        "password": get_password_hash("password123"),
        "role": "driver",
        "blocked": False
    }
    driver2_profile = {
        "_id": driver2_id,
        "name": "Sarah Smith",
        "email": "sarah@drivexpert.com",
        "phone": "9876543244",
        "address": "Indiranagar, Bengaluru, Karnataka, India",
        "license_number": "DL-KA03-77451",
        "years_of_experience": 12,
        "vehicle_types_driven": ["Luxury", "SUV", "Automatic"],
        "rate_per_hour": 25.0,
        "profile_photo": None,
        "driving_license_doc": None,
        "rating": 4.95,
        "num_reviews": 24,
        "verified": True,
        "available": True,
        "location": {
            "type": "Point",
            "coordinates": [77.6408, 12.9716] # Indiranagar, Bengaluru
        }
    }

    # 5. Add Verified Driver 3 (Budget Rate)
    driver3_id = ObjectId()
    driver3_user = {
        "_id": driver3_id,
        "name": "Bob Brown",
        "email": "bob@drivexpert.com",
        "phone": "9876543255",
        "password": get_password_hash("password123"),
        "role": "driver",
        "blocked": False
    }
    driver3_profile = {
        "_id": driver3_id,
        "name": "Bob Brown",
        "email": "bob@drivexpert.com",
        "phone": "9876543255",
        "address": "Jayanagar, Bengaluru, Karnataka, India",
        "license_number": "DL-KA05-55219",
        "years_of_experience": 3,
        "vehicle_types_driven": ["Hatchback", "Sedan"],
        "rate_per_hour": 12.0,
        "profile_photo": None,
        "driving_license_doc": None,
        "rating": 4.2,
        "num_reviews": 5,
        "verified": True,
        "available": True,
        "location": {
            "type": "Point",
            "coordinates": [77.5708, 12.9300] # Jayanagar, Bengaluru
        }
    }

    # 6. Add Unverified Driver (Awaiting Approval)
    driver4_id = ObjectId()
    driver4_user = {
        "_id": driver4_id,
        "name": "Tom Clark",
        "email": "tom@drivexpert.com",
        "phone": "9876543266",
        "password": get_password_hash("password123"),
        "role": "driver",
        "blocked": False
    }
    driver4_profile = {
        "_id": driver4_id,
        "name": "Tom Clark",
        "email": "tom@drivexpert.com",
        "phone": "9876543266",
        "address": "Koramangala, Bengaluru, Karnataka, India",
        "license_number": "DL-KA01-99124",
        "years_of_experience": 5,
        "vehicle_types_driven": ["SUV", "Sedan"],
        "rate_per_hour": 16.0,
        "profile_photo": "/uploads/mock_profile.jpg",
        "driving_license_doc": "/uploads/mock_license.jpg",
        "rating": 0.0,
        "num_reviews": 0,
        "verified": False, # Requires Admin approval
        "available": True,
        "location": {
            "type": "Point",
            "coordinates": [77.6101, 12.9550] # Koramangala, Bengaluru
        }
    }

    # Insert Users
    await db.get_collection("users").insert_many([
        admin_user, 
        customer_user, 
        driver1_user, 
        driver2_user, 
        driver3_user, 
        driver4_user
    ])
    
    # Insert Drivers Profile
    await db.get_collection("drivers").insert_many([
        driver1_profile, 
        driver2_profile, 
        driver3_profile, 
        driver4_profile
    ])

    print("Successfully seeded all data!")
    print("\nAccount Logins:")
    print("---------------------------------------")
    print("Admin:    admin@drivexpert.com    / admin123")
    print("Customer: customer@drivexpert.com / password123")
    print("Driver:   driver@drivexpert.com   / password123")
    print("---------------------------------------")

if __name__ == "__main__":
    asyncio.run(seed_database())
