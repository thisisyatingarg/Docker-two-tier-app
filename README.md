# Docker-two-tier-app
2-tier app by using Docker

# Deployment workflow
1. Build the application image from the repository revision checked out by your local environment or CI job.
2. Start the stack with Docker Compose so the backend and MySQL services come up together.
3. After startup, create the `messages` table in MySQL if it is not already present.
4. Use the documented backup and restore process for the MySQL volume to protect persistent data.
5. Validate that the backend is reachable and that database connectivity is working before considering the deployment complete.

# After the deployment, you shall face - Programming error (*MySQL error - table not found);
 - Sol: Create the messages table in your MySQL database: (In Mysql running conatiner)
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
