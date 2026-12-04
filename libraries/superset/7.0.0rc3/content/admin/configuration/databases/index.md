# Supported databases

Connection details for every database engine Superset 7.0 documents, generated from `docs/src/data/databases.json` (the data the live site's database pages are built from). Connect a database by installing its driver (PyPI package) and entering a SQLAlchemy URI under Settings > Database Connections.

| Database | Category | Driver (PyPI) | Score |
|---|---|---|---|
| [Amazon Athena](amazon-athena.md) | Cloud - AWS | pyathena[pandas] | 30 |
| [Amazon DynamoDB](amazon-dynamodb.md) | Cloud - AWS | pydynamodb | 32 |
| [Amazon Redshift](amazon-redshift.md) | Cloud - AWS | sqlalchemy-redshift | 44 |
| [Apache DataFusion](apache-datafusion.md) | Apache Projects | flightsql-dbapi | 24 |
| [Apache Doris](apache-doris.md) | Apache Projects | pydoris | 79 |
| [Apache Drill](apache-drill.md) | Apache Projects | sqlalchemy-drill | 50 |
| [Apache Druid](apache-druid.md) | Apache Projects | pydruid | 47 |
| [Apache Hive](apache-hive.md) | Apache Projects | pyhive | 140 |
| [Apache Impala](apache-impala.md) | Apache Projects | impyla | 37 |
| [Apache IoTDB](apache-iotdb.md) | Apache Projects | apache-iotdb | 20 |
| [Apache Kylin](apache-kylin.md) | Apache Projects | kylinpy | 28 |
| [Apache Phoenix](apache-phoenix.md) | Apache Projects | phoenixdb | 28 |
| [Apache Pinot](apache-pinot.md) | Apache Projects | pinotdb | 32 |
| [Apache Solr](apache-solr.md) | Apache Projects | sqlalchemy-solr | 20 |
| [Apache Spark SQL](apache-spark-sql.md) | Apache Projects | pyhive | 140 |
| [Arc](arc.md) | Other Databases | arc-superset-arrow | 28 |
| [Ascend](ascend.md) | Other Databases | impyla | 38 |
| [Aurora MySQL](aurora-mysql.md) | Traditional RDBMS | mysqlclient | 59 |
| [Aurora MySQL (Data API)](aurora-mysql-data-api.md) | Traditional RDBMS | mysqlclient | 59 |
| [Aurora PostgreSQL](aurora-postgresql.md) | Traditional RDBMS | psycopg2 | 94 |
| [Aurora PostgreSQL (Data API)](aurora-postgresql-data-api.md) | Traditional RDBMS | psycopg2 | 94 |
| [Azure Data Explorer](azure-data-explorer.md) | Cloud - Azure | sqlalchemy-kusto | 54 |
| [Azure Data Explorer (KQL)](azure-data-explorer-kql.md) | Cloud - Azure |  | 40 |
| [Azure Synapse](azure-synapse.md) | Cloud - Azure | pymssql | 44 |
| [ClickHouse](clickhouse.md) | Analytical Databases | clickhouse-connect>=0.13.0 | 61 |
| [ClickHouse (sqlalchemy)](clickhouse-sqlalchemy.md) | Analytical Databases |  | 51 |
| [Cloudflare D1](cloudflare-d1.md) | Other Databases | sqlalchemy-d1 | 31 |
| [CockroachDB](cockroachdb.md) | Other Databases | sqlalchemy-cockroachdb, psycopg2-binary | 94 |
| [Couchbase](couchbase.md) | Search & NoSQL | couchbase-sqlalchemy | 27 |
| [CrateDB](cratedb.md) | Other Databases | crate, sqlalchemy-cratedb | 28 |
| [Databend](databend.md) | Other Databases | databend-sqlalchemy | 51 |
| [Databend (legacy)](databend-legacy.md) | Other Databases |  | 51 |
| [Databricks](databricks.md) | Cloud Data Warehouses | apache-superset[databricks] | 70 |
| [Databricks (legacy)](databricks-legacy.md) | Cloud Data Warehouses |  | 70 |
| [Databricks Interactive Cluster](databricks-interactive-cluster.md) | Cloud Data Warehouses | pyhive | 140 |
| [Databricks SQL Endpoint](databricks-sql-endpoint.md) | Cloud Data Warehouses |  | 30 |
| [Denodo](denodo.md) | Other Databases | psycopg2 | 27 |
| [Dremio](dremio.md) | Other Databases | sqlalchemy_dremio | 28 |
| [DuckDB](duckdb.md) | Other Databases | duckdb-engine | 38 |
| [Elasticsearch](elasticsearch.md) | Search & NoSQL | elasticsearch-dbapi | 37 |
| [Exasol](exasol.md) | Other Databases | sqlalchemy-exasol | 28 |
| [Firebird](firebird.md) | Other Databases | sqlalchemy-firebird | 26 |
| [Firebolt](firebolt.md) | Other Databases | firebolt-sqlalchemy | 28 |
| [Google BigQuery](google-bigquery.md) | Cloud - Google | sqlalchemy-bigquery | 83 |
| [Google Datastore](google-datastore.md) | Cloud - Google | python-datastore-sqlalchemy | 73 |
| [Google Sheets](google-sheets.md) | Cloud - Google | shillelagh[gsheetsapi] | 61 |
| [Greenplum](greenplum.md) | Other Databases | sqlalchemy-greenplum, psycopg2 | 94 |
| [Hologres](hologres.md) | Other Databases | psycopg2 | 34 |
| [IBM Db2](ibm-db2.md) | Other Databases | ibm_db_sa | 38 |
| [IBM Db2 for i](ibm-db2-for-i.md) | Other Databases | ibm_db_sa | 38 |
| [IBM Netezza Performance Server](ibm-netezza-performance-server.md) | Other Databases | nzalchemy | 28 |
| [MariaDB](mariadb.md) | Traditional RDBMS | mysqlclient | 59 |
| [Microsoft SQL Server](microsoft-sql-server.md) | Cloud - Azure | pymssql | 44 |
| [MonetDB](monetdb.md) | Other Databases | sqlalchemy-monetdb, pymonetdb | 26 |
| [MongoDB](mongodb.md) | Other Databases | pymongosql | 32 |
| [MotherDuck](motherduck.md) | Other Databases | duckdb, duckdb-engine | 58 |
| [MySQL](mysql.md) | Traditional RDBMS | mysqlclient | 59 |
| [OceanBase](oceanbase.md) | Other Databases | oceanbase_py | 59 |
| [Ocient](ocient.md) | Other Databases | sqlalchemy-ocient | 38 |
| [OpenSearch (OpenDistro)](opensearch-opendistro.md) | Other Databases |  | 26 |
| [Oracle](oracle.md) | Other Databases | oracledb | 28 |
| [Parseable](parseable.md) | Other Databases | sqlalchemy-parseable | 28 |
| [PostgreSQL](postgresql.md) | Traditional RDBMS | psycopg2 | 94 |
| [Presto](presto.md) | Query Engines | pyhive | 159 |
| [RisingWave](risingwave.md) | Other Databases | sqlalchemy-risingwave | 94 |
| [SAP HANA](sap-hana.md) | Other Databases | hdbcli, sqlalchemy-hana | 27 |
| [SAP Sybase](sap-sybase.md) | Other Databases | sqlalchemy-sybase, pyodbc | 44 |
| [SQLite](sqlite.md) | Traditional RDBMS |  | 41 |
| [Shillelagh](shillelagh.md) | Other Databases | shillelagh[gsheetsapi] | 41 |
| [SingleStore](singlestore.md) | Other Databases | singlestoredb | 68 |
| [Snowflake](snowflake.md) | Cloud Data Warehouses | snowflake-sqlalchemy | 72 |
| [StarRocks](starrocks.md) | Analytical Databases | starrocks | 89 |
| [Superset meta database](superset-meta-database.md) | Other Databases |  | 31 |
| [TDengine](tdengine.md) | Other Databases | taospy, taos-ws-py | 25 |
| [Teradata](teradata.md) | Other Databases | teradatasqlalchemy | 27 |
| [TimescaleDB](timescaledb.md) | Other Databases | psycopg2 | 34 |
| [Trino](trino.md) | Query Engines | trino | 149 |
| [Vertica](vertica.md) | Analytical Databases | sqlalchemy-vertica-python | 34 |
| [YDB](ydb.md) | Other Databases | ydb-sqlalchemy | 23 |
| [YugabyteDB](yugabytedb.md) | Other Databases | psycopg2 | 34 |
| [base](base.md) | Other Databases |  | 109 |
