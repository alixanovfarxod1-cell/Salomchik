import  psycopg2

def get_connection():
    x = psycopg2.connect(
        dbname = 'postgres',
        user = 'postgres',
        password = '123456',
        host = 'localhost',
        port = '5432'
    )
    return  x


def asosiy_menyu():
    print("""===ASOSIY MENYU===
1.
2.
3.""")
    tanlov = int(input("Tanlov kiriting:" ))
    if tanlov ==1:

    elif tanlov ==2:

asosiy_menyu()


















































































































