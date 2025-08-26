from os import getenv
from dotenv import load_dotenv
from polars import LazyFrame, read_database_uri
from pymssql.exceptions import OperationalError
load_dotenv()

def __conn_str(dbname: str) -> str:
    return "mssql+pymssql://{0}:{1}@{2}:{3}/{4}".format(
        getenv("Username"),
        getenv("Password"),
        getenv("Server"),
        getenv("Port"),
        dbname
    )

src_conn = __conn_str(getenv("SRC_DB"))
dest_conn = __conn_str(getenv("DEST_DB"))

def read_data(tabsrc: str, columns: tuple[str] = (), limit: int = None) -> LazyFrame:
    return read_database_uri(
        query=f"select {"*" if columns == () else ",".join(columns)} from {tabsrc.split()[0]}{"" if limit is None else f" limit {limit}"}",
        uri=src_conn
    ).lazy()


def write_data(df: LazyFrame, tabdest: str, if_table_exists: str = "append") -> None:
    try:
        df.collect().write_database(
            table_name=tabdest,
            connection=dest_conn,
            if_table_exists=if_table_exists
        )
    except OperationalError as e:
        print(e)

