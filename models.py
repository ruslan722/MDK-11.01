from peewee import *
import datetime

# Подключение к базе данных MySQL
db = MySQLDatabase(
    'apteka',
    user='root',
    password='root',
    host='localhost',
    port=3306
)

class BaseModel(Model):
    class Meta:
        database = db

class Medication(BaseModel):
    id = AutoField()
    name = CharField(max_length=100)
    description = TextField(null=True)
    price = DecimalField(max_digits=10, decimal_places=2)
    quantity = IntegerField()
    expiration_date = DateField()
    manufacturer = CharField(max_length=100)
    prescription_required = BooleanField(default=False)
    created_at = DateTimeField(default=datetime.datetime.now)
    
    class Meta:
        table_name = 'medications'

class Supplier(BaseModel):
    id = AutoField()
    name = CharField(max_length=100)
    contact_person = CharField(max_length=100, null=True)
    phone = CharField(max_length=20)
    email = CharField(max_length=100, null=True)
    address = TextField(null=True)
    
    class Meta:
        table_name = 'suppliers'

class Sale(BaseModel):
    id = AutoField()
    medication = ForeignKeyField(Medication, backref='sales')
    quantity_sold = IntegerField()
    sale_date = DateTimeField(default=datetime.datetime.now)
    total_amount = DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        table_name = 'sales'

def create_tables():
    with db:
        db.create_tables([Medication, Supplier, Sale])

if __name__ == '__main__':
    create_tables()