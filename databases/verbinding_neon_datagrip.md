# Verbinding maken tussen NEON en DataGrip

1. Ga naar Neon Console > Project Dashboard > Connect
2. Kies Branch, Role en Database
3. Je krijgt een string zoals:
postgresql://alex:AbC123dEf@ep-cool-darkness-123456.us-east-2.aws.neon.tech/dbname?sslmode=require&channel_binding=require
Je hebt nodig: 
hostname: ep-....aws.neon.tech
port: 5432 
database name
role (user)
password


hostname: ep-long-sunset-b1b6wdi4-pooler.c-5.eu-central-1.aws.neon.tech
port: 5432
database name: neondb
role (user): neondb_owner
password: npg_8g1vsWjKtQwn
postgresql://neondb_owner:npg_8g1vsWjKtQwn@ep-long-sunset-b1b6wdi4-pooler.c-5.eu-central-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require