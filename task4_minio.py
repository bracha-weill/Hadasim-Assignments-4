from minio import Minio
from minio.error import S3Error
import random,string
from io import BytesIO

#יצירת לקוח S3
client = Minio(
    "localhost:9000",
    access_key="minioadmin",
    secret_key="minioadmin123",
    secure=False
)

bucket_name = "task4-bucket"

#פונקציה שמחזירה מחרוזת רנדומלית באורך דיפולטיבי 5
def random_string(length=5):
    return ''.join(random.choices(string.ascii_lowercase, k=length))

#יצירת שם ונתונים רנדומליים (שולח לפונקציה שמחזירה מחרוזת רנדומלית)
object_name = f"{random_string()}.txt"
data = f"Random data: {random_string(15)}"

#יצירת האוביקט והעלאה לbucket שב minio
client.put_object(
    bucket_name,
    object_name,
    BytesIO(data.encode("utf-8")),
    length=len(data)
)

#פלט שהאוביקט נוצר והשם שלו
print(f"Created object: {object_name}")

#הצגת כל האוביקטים הקיימים
def present_objects():
    print("Existing objects:")
    for obj in client.list_objects(bucket_name):
        print("-", obj.object_name)

#קריאת נתונים של אוביקט קיים
def get_object(bucket_name,object_name):
    res = client.get_object(bucket_name,object_name)
    object = res.read().decode("utf-8")
    res.close()
    res.release_conn()
    print("Object content:")
    print(object)

#מחיקת אובייקט לפי שם אוביקט ושם bucket
def delete_object(bucket_name,object_name):
    client.remove_object(bucket_name,object_name)
    print(f"Deleted object: {object_name}")

def update_object(bucket_name,object_name):
    updated_data = f"Updated content: {random_string(15)}"
    data_stream = BytesIO(updated_data.encode("utf-8"))
    client.put_object(
        bucket_name,
        object_name,
        data_stream,
        length=len(updated_data)
    )
    print(f"Object '{object_name}' updated with random data.")