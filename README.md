# Docker-two-tier-app
2-tier app by using Docker

The application initializes its MySQL schema automatically from `message.sql` during container startup, so no manual post-deployment table creation is required.

## Deployment

1. Configure the deployment environment variables used by `docker-compose.yml` as needed:
   - `MYSQL_USER`
   - `MYSQL_PASSWORD`
   - `MYSQL_ROOT_PASSWORD`
   - `MYSQL_DB`
2. Start the stack with Docker Compose.
3. The MySQL container loads the schema from `message.sql` on first startup and the backend connects to the database using the configured values.

## Notes

- The database is intended to be reachable only inside the compose network.
- If the volume already contains existing MySQL data, schema bootstrap from `message.sql` will not run again; in that case, apply any required schema changes through the normal database migration process.

