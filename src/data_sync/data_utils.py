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
        return self.driver.execute_query(cypher, batch=batch)

    def writeNodes(self,label,res,property="name"):
        cypher=f"""
        UNWIND $batch as item
        MERGE (:{label}{{id:item.id,{property}:item.{property}}})
        """

        self.driver.execute_query(cypher,batch=self.unique_res(res))

    def unqiue_res(self,res):
        seen_ids = set()
        unique_res = []
        for res_list in res:
            if res_list["id"] not in seen_ids:
                seen_ids.add(res_list["id"])
                unique_res.append(res_list)
        return unique_res

    def writeRelations(self,start_label,end_label,type,cypher,batch,is_food_type=False):
        ans = []
        res = self.writeBatchCustomNodes(cypher,batch=batch).records
        print("res",len(res))
        for record in res:
            ans.append(
                {
                    "start_id": record["start_id"],
                    "end_id": record["end_id"]
                }
            )
        print(len(ans))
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
        # self.driver.execute_query(cypher,batch=ans)




