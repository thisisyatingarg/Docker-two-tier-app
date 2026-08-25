# Docker-two-tier-app
2-tier app by using Docker

# After the deployment, you shall face - Programming error (*MySQL error - table not found);
 - Sol: The MySQL schema is initialized automatically from `message.sql` during container startup. If you need to reinitialize an existing database volume, stop the stack, remove the `mysql-data` volume, and redeploy so the init script runs again.
# Step 1
 ```bash 
     docker exec -it <ID> sh   #( To enter mysql running container - *ID = container ID) 
     mysql -u root -p          #(To access MySQL tables, db, etc.) [password - admin]
```
# Step 2
# After above steps you able access and create db, tables in mysql. 
```bash
    show databases;   #(To see all present db)
    use myDB;         #( To changed DB) [*myDB database used in code and config file]
```
# Step 3
# Now Create the messages table in your MySQL(myDB) database:
```bash
   CREATE TABLE messages (
         id INT AUTO_INCREMENT PRIMARY KEY,
         message TEXT
   );
```
