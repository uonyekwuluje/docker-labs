# Mysqldb Stack
MysqlDB Stack.

## Docker Commands
Start and tear down container
```
docker-compose up -d      
docker-compose up -d --force-recreate
docker-compose up -d --force-recreate --remove-orphans
docker-compose down
docker-compose down --remove-orphans
```

Check Process
```
docker-compose ps
```

Delete Volume
```
docker volume ls
docker volume rm mysqldb-infra_data
```

## Connect
```
# Connect
----------------------------------------------------------
docker exec -it mysqldb bash
mysql -uroot -ppassword mysqldb
```

## Reference
* https://hub.docker.com/r/mysql/mysql-server/tags

## Library
* pip3 install mysql-connector
