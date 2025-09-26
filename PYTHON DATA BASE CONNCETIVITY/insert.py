#python data base connectivity insert

import mysql.connector
con=mysql.connector.connect(host="localhost",user="root",passwd="jagadesh",database="india2024")
obj=con.cursor()
q="insert into gambhir(gid,gname)values(%s,%s)"
v=(4,"ramu")
obj.execute(q,v)
con.commit
con.close()


v=[(4,"ramu"),(5,"sasi"),(6,"masthan")] #many inputs inserts at a time
#obj.executemany(q,v)
#alter statement is used to create and delete a column
#alter table gambhiradd age int
 # ater table gambhir drop column age int #mysql

#obj.execute("alter table gambhir add age int") #python
#obj.execute("alter table gambhir drop age")
# 1 ramesh --n->sasi update: it will update the values
#update table name set column named =value where condition

#update gambhir set gname = "sasi" where gid=1  # mysqlcommand 
#obj.execute("update table gambhir set gname='sasi' where gid = 1")
# Delete table explain it is useful for you to delete a row
# delete from table name where condition; #mysql
# delete from gambhir where gid=1; #mysql command
#obj.execute("delete from gambhir where gid =1")
#obj.execute("select * from tablename")
#res=obj.fetchone() ---only one
#res=obj.fetchall() ---all
