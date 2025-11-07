from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
from pymysql.constants import CLIENT
import os

load_dotenv()

db_url = f"mysql+pymysql://{os.getenv('dbuser')}:{os.getenv('dbpassword')}@{os.getenv('dbhost')}:{os.getenv('dbport')}/{os.getenv('dbname')}"

engine = create_engine(
    db_url,
    connect_args={"client_flag": CLIENT.MULTI_STATEMENTS}
)

session = sessionmaker(bind=engine)
db = session()

# Creating tables
create_table_query = text("""
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS states (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    capital VARCHAR(50) NOT NULL,
    region VARCHAR(20) NOT NULL,
    slogan VARCHAR(200),
    population INT,
    landmarks TEXT
);
""")
db.execute(create_table_query)
db.commit()
print("Tables created successfully!")

# Populating the states
def populate_states():
    states_data = [
        {"name": "Abia", "capital": "Umuahia", "region": "South East", "slogan": "God's Own State", "population": 2845380, "landmarks": "Arochukwu Caves"},
        {"name": "Adamawa", "capital": "Yola", "region": "North East", "slogan": "Land of Beauty", "population": 3178950, "landmarks": "Mandara Mountains"},
        {"name": "Akwa Ibom", "capital": "Uyo", "region": "South South", "slogan": "Land of Promise", "population": 5391371, "landmarks": "Ibeno Beach"},
        {"name": "Anambra", "capital": "Awka", "region": "South East", "slogan": "Light of the Nation", "population": 5618968, "landmarks": "Ogbunike Caves"},
        {"name": "Bauchi", "capital": "Bauchi", "region": "North East", "slogan": "Pearl of Tourism", "population": 4673070, "landmarks": "Yankari Game Reserve"},
        {"name": "Bayelsa", "capital": "Yenagoa", "region": "South South", "slogan": "Glory of all Lands", "population": 2009824, "landmarks": "Oloibiri Oil Museum"},
        {"name": "Benue", "capital": "Makurdi", "region": "North Central", "slogan": "Food Basket of the Nation", "population": 4124616, "landmarks": "Benue River"},
        {"name": "Borno", "capital": "Maiduguri", "region": "North East", "slogan": "Home of Peace", "population": 5516046, "landmarks": "Lake Chad"},
        {"name": "Cross River", "capital": "Calabar", "region": "South South", "slogan": "The People's Paradise", "population": 3847878, "landmarks": "Obudu Cattle Ranch"},
        {"name": "Delta", "capital": "Asaba", "region": "South South", "slogan": "The Big Heart", "population": 5708950, "landmarks": "Ogwashi-Uku Dam"},
        {"name": "Ebonyi", "capital": "Abakaliki", "region": "South East", "slogan": "Salt of the Nation", "population": 2859794, "landmarks": "Ukawu Salt Lakes"},
        {"name": "Edo", "capital": "Benin City", "region": "South South", "slogan": "Heartbeat of the Nation", "population": 3504832, "landmarks": "Benin Moat"},
        {"name": "Ekiti", "capital": "Ado-Ekiti", "region": "South West", "slogan": "Land of Honour", "population": 2724296, "landmarks": "Ikogosi Warm Springs"},
        {"name": "Enugu", "capital": "Enugu", "region": "South East", "slogan": "Coal City State", "population": 4119847, "landmarks": "Ngwo Pine Forest"},
        {"name": "Gombe", "capital": "Gombe", "region": "North East", "slogan": "Jewel in the Savannah", "population": 2733450, "landmarks": "Tula Highlands"},
        {"name": "Imo", "capital": "Owerri", "region": "South East", "slogan": "Eastern Heartland", "population": 4489633, "landmarks": "Oguta Lake"},
        {"name": "Jigawa", "capital": "Dutse", "region": "North West", "slogan": "The New World", "population": 4520916, "landmarks": "Birnin Kudu Rock Paintings"},
        {"name": "Kaduna", "capital": "Kaduna", "region": "North West", "slogan": "Centre of Learning", "population": 8239555, "landmarks": "Kajuru Castle"},
        {"name": "Kano", "capital": "Kano", "region": "North West", "slogan": "Centre of Commerce", "population": 11047379, "landmarks": "Kano City Wall"},
        {"name": "Katsina", "capital": "Katsina", "region": "North West", "slogan": "Home of Hospitality", "population": 5812222, "landmarks": "Emir's Palace"},
        {"name": "Kebbi", "capital": "Birnin Kebbi", "region": "North West", "slogan": "Land of Equity", "population": 4431154, "landmarks": "Argungu Festival"},
        {"name": "Kogi", "capital": "Lokoja", "region": "North Central", "slogan": "The Confluence State", "population": 4285728, "landmarks": "Confluence of Rivers Niger and Benue"},
        {"name": "Kwara", "capital": "Ilorin", "region": "North Central", "slogan": "State of Harmony", "population": 3646645, "landmarks": "Esie Museum"},
        {"name": "Lagos", "capital": "Ikeja", "region": "South West", "slogan": "Centre of Excellence", "population": 14900000, "landmarks": "Lekki Conservation Centre"},
        {"name": "Nasarawa", "capital": "Lafia", "region": "North Central", "slogan": "Home of Solid Minerals", "population": 2533842, "landmarks": "Farin Ruwa Waterfall"},
        {"name": "Niger", "capital": "Minna", "region": "North Central", "slogan": "The Power State", "population": 4216515, "landmarks": "Gurara Waterfalls"},
        {"name": "Ogun", "capital": "Abeokuta", "region": "South West", "slogan": "Gateway State", "population": 4948620, "landmarks": "Olumo Rock"},
        {"name": "Ondo", "capital": "Akure", "region": "South West", "slogan": "Sunshine State", "population": 4514414, "landmarks": "Idanre Hills"},
        {"name": "Osun", "capital": "Osogbo", "region": "South West", "slogan": "State of the Living Spring", "population": 4904186, "landmarks": "Osun-Osogbo Sacred Grove"},
        {"name": "Oyo", "capital": "Ibadan", "region": "South West", "slogan": "Pace Setter State", "population": 7818131, "landmarks": "Cocoa House"},
        {"name": "Plateau", "capital": "Jos", "region": "North Central", "slogan": "Home of Peace and Tourism", "population": 4068296, "landmarks": "Shere Hills"},
        {"name": "Rivers", "capital": "Port Harcourt", "region": "South South", "slogan": "Treasure Base of the Nation", "population": 5757178, "landmarks": "Port Harcourt Tourist Beach"},
        {"name": "Sokoto", "capital": "Sokoto", "region": "North West", "slogan": "Seat of the Caliphate", "population": 5221577, "landmarks": "Sultan's Palace"},
        {"name": "Taraba", "capital": "Jalingo", "region": "North East", "slogan": "Nature's Gift to the Nation", "population": 3082756, "landmarks": "Mambilla Plateau"},
        {"name": "Yobe", "capital": "Damaturu", "region": "North East", "slogan": "Pride of the Sahel", "population": 2948038, "landmarks": "Dagona Birds Sanctuary"},
        {"name": "Zamfara", "capital": "Gusau", "region": "North West", "slogan": "Farming is Our Pride", "population": 3925705, "landmarks": "Kiyawa Town"},
        {"name": "FCT", "capital": "Abuja", "region": "Central", "slogan": "Center of Unity", "population": 3088458, "landmarks": "Aso Rock"}
    ]
    result = db.execute(text("SELECT COUNT(*) FROM states")).fetchone()
    if result and result[0] == 0:
        for state in states_data:
            db.execute(
                text(
                    "INSERT INTO states (name, capital, region, slogan, population, landmarks) "
                    "VALUES (:name, :capital, :region, :slogan, :population, :landmarks)"
                ),
                state
            )
        db.commit()
        print("States populated successfully!")
    else:
        print("States table already has data. Skipping population.")

populate_states()
