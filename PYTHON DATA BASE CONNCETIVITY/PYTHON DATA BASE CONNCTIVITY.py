# ptrhon data base connectivity


# step 1: import mysql.connector
# step 2: establish using connect()
# step 3: we need to create thr curser object that means used to create the cursor class
# which is used to accesss the python statements in sql
#step 4: execute the query

import mysql.connector
con=mysql.connector.connect(host="localhost",user="root",passwd="123345")
c=con.cursor()
c.execute("create database india2024")
c.close()
# create table tablename(columnname1 dtattype,columnname2,datatype)
# use india2024;
#database changed
#create table rohit(playerid int,playername varchar(10));
