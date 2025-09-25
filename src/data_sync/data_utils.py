import pymysql
from neo4j import GraphDatabase
from pymysql.cursors import DictCursor

from configuration import config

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
        MERGE (:{label}{{id:item.id,{property}:item.{property}}})
        """
        self.driver.execute_query(cypher,batch=res)

    def writeRelations(self,start_label,end_label,type,start_id,end_id,res,is_food_type=False):
        print(len(res))
        if is_food_type:
            cypher = f"""
                        UNWIND $batch as item
                        MATCH (start:{start_label}{{id:item.{start_id}}}),(end:{end_label}{{id:item.end_id,disease_id:item.{end_id}}})
                        MERGE (start)-[:{type}]->(end)
                        """
        else:
            cypher = f"""
                        UNWIND $batch as item
                        MATCH (start:{start_label}{{id:item.{start_id}}}),(end:{end_label}{{id:item.{end_id}}})
                        MERGE (start)-[:{type}]->(end)
                        """
        self.driver.execute_query(cypher,batch=res)




