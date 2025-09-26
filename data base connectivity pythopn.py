import Mysql.connector
conn=mysql.connector.connect(host="localhost",user="root",passwd="Sasi@2002")
c=conn.cursor()
c.execute("show databases")
for i in c:
    print(i)
