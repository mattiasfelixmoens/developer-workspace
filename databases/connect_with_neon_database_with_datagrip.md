# Connect with NEON PostgreSQL database with DataGrip

1. Go to Neon Console > Project Dashboard > Connect
2. Select Branch, Role, and Database
3. You get a string such as:

```
postgresql://alex:AbC123dEf@ep-cool-darkness-123456.us-east-2.aws.neon.tech/dbname?sslmode=require&channel_binding=require
```

What you need: 
hostname: ep-....aws.neon.tech
port: 5432 
database name
role (user)
password