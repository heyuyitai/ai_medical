import pymysql
from neo4j import GraphDatabase
from pymysql.cursors import DictCursor

from configuration import config


# class Sql_Reader:
#     def __init__(self):
#         self.conn=pymysql.connect(**config.SQL_CONFIG)
#         self.cursor=self.conn.cursor(DictCursor)
#
#     def read(self,sql):
#         self.cursor.execute(sql)
#         res=self.cursor.fetchall()
#         return res

class Neo4jWriter:
    def __init__(self):
        self.driver=GraphDatabase.driver(**config.NEO4j_CONFIG)

    def readQueryInfo(self,cypher):
        return self.driver.execute_query(cypher)

    def writeBatchCustomNodes(self,cypher,batch):
        self.driver.execute_query(cypher, batch=batch)

    def writeNodes(self,label,res,property="name"):
        cypher=f"""
        UNWIND $batch as item
        MERGE (:{label}{{id:item.id,{property}:item.{property},disease_id:item.disease_id}})
        """
        self.driver.execute_query(cypher,batch=res)

    def writeRelations(self,start_label,end_label,type,cypher,is_food_type=False,can_eat=True):
        ans = []
        res = self.readQueryInfo(cypher).records
        print(len(res))
        for record in res:
            ans.append(
                {
                    "start_id": record["start_id"],
                    "end_id": record["end_id"]
                }
            )
        print(ans)
        if is_food_type:
            cypher = f"""
                        UNWIND $batch as item
                        MATCH (start:{start_label}{{id:item.start_id}}),(end:{end_label}{{id:item.end_id,disease_id:item.start_id}})
                        MERGE (start)-[:{type}]->(end)
                        """
        else:
            cypher = f"""
                        UNWIND $batch as item
                        MATCH (start:{start_label}{{id:item.start_id}}),(end:{end_label}{{id:item.end_id}})
                        MERGE (start)-[:{type}]->(end)
                        """
        self.driver.execute_query(cypher,batch=ans)




