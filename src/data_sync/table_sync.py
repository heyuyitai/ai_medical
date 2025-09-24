from data_sync.Labels import labels, relations
from data_sync.data_utils import Neo4jWriter
from process import Processor


class Table_sync:
    def __init__(self):
        self.labels=labels()
        self.relations=relations()
        self.processor=Processor()
        self.neo4j_writer=Neo4jWriter()

    def sync_disease(self):
        cypher = f"""
                UNWIND $batch as item
                MERGE (:{self.labels.DISEASE}{{id:item.id,name:item.name,desc:item.desc}})
                """
        res=self.processor.get_disease_name_and_desc()
        self.neo4j_writer.writeBatchCustomNodes(cypher,batch=res)

    def sync_department(self):
        res=self.processor.get_department_name()
        self.neo4j_writer.writeNodes(self.labels.DEPARTMENT,res)

    def sync_acompany(self):
        res=self.processor.get_acompany()
        self.neo4j_writer.writeNodes(self.labels.ACOMPANY,res)

    def sync_symptom(self):
        res=self.processor.get_symptom()
        self.neo4j_writer.writeNodes(self.labels.SYMPTOM,res)

    def sync_cause(self):
        res=self.processor.get_cause()
        self.neo4j_writer.writeNodes(self.labels.CAUSE,res,property="desc")

    def sync_drug(self):
        res=self.processor.get_drug()
        self.neo4j_writer.writeNodes(self.labels.DRUG,res)

    def sync_food(self):
        cypher = f"""
             UNWIND $batch as item
             MERGE (:{self.labels.FOOD}{{id:item.id,name:item.name,disease_id:item.disease_id,can_eat:item.can_eat}})
             """
        res=self.processor.get_eat()
        self.neo4j_writer.writeBatchCustomNodes(cypher=cypher,batch=self.neo4j_writer.unqiue_res(res))

    def sync_way(self):
        res=self.processor.get_way()
        self.neo4j_writer.writeNodes(self.labels.WAY,res)

    def sync_prevent(self):
        res = self.processor.get_prevent()
        self.neo4j_writer.writeNodes(self.labels.PREVENT, res, property="desc")

    def sync_check(self):
        res=self.processor.get_check()
        self.neo4j_writer.writeNodes(self.labels.CHECK,res)

    def sync_treat(self):
        res=self.processor.get_treat()
        self.neo4j_writer.writeNodes(self.labels.TREAT,res)

    def sync_people(self):
        res=self.processor.get_people()
        self.neo4j_writer.writeNodes(self.labels.PEOPLE,res)

    def sync_duration(self):
        res=self.processor.get_duration()
        self.neo4j_writer.writeNodes(self.labels.DURATION,res)

    def get_disease_id(self):
        cypher_disease = f"""
                MATCH (d:{self.labels.DISEASE})
                RETURN d.id as id
                """
        disease_query = self.neo4j_writer.readQueryInfo(cypher_disease)
        batch = []
        for disease_record in disease_query.records:
            batch.append({
                "id": disease_record["id"]
            })
        return batch

    def _sync_disease_to_base(self,end_label,type):
        start_label=self.labels.DISEASE
        batch=self.get_disease_id()
        print("batch",len(batch))
        cypher = f"""
        UNWIND $batch as item
        MATCH (n:{end_label}{{disease_id:item.id}})
        RETURN n.disease_id as start_id, n.id as end_id
        """
        self.neo4j_writer.writeRelations(start_label,end_label,type,cypher,batch)


    def _sync_base_to_disease(self,start_label,type):
        end_label=self.labels.DISEASE
        batch=self.get_disease_id()
        cypher = f"""
        UNWIND $batch as item
        MATCH (n:{start_label}{{disease_id:item.id}})
        RETURN n.disease_id as end_id, n.id as start_id
        """
        self.neo4j_writer.writeRelations(start_label,end_label,type,cypher,batch)

    def sync_disease_to_acompany(self):
        self._sync_disease_to_base(end_label=self.labels.ACOMPANY,type=self.relations.ACOMPANY)


    def sync_disease_to_department(self):
        self._sync_disease_to_base(end_label=self.labels.DEPARTMENT,type=self.relations.BELONG)

    def sync_disease_to_symptom(self):
        self._sync_disease_to_base(end_label=self.labels.SYMPTOM,type=self.relations.HAVE)

    def sync_cause_to_disease(self):
        self._sync_base_to_disease(start_label=self.labels.CAUSE,type=self.relations.CAUSE)

    def sync_disease_to_drug(self):
        self._sync_disease_to_base(end_label=self.labels.DRUG,type=self.relations.COMMON_USE)


    def _sync_disease_base_eat(self,can_eat):
        start_label = self.labels.DISEASE
        end_label = self.labels.FOOD
        type=self.relations.EAT if can_eat else self.relations.NOT_EAT
        batch=self.get_disease_id()
        cypher = f"""
            UNWIND $batch as item
            MATCH (n:{end_label}{{disease_id:item.id}})
            WHERE n.can_eat={can_eat}
            RETURN n.disease_id as start_id, n.id as end_id,n.can_eat as can_eat,n.name as name
           """
        self.neo4j_writer.writeRelations(start_label, end_label, type, cypher,batch,is_food_type=True)

    def sync_disease_to_eat(self):
        self._sync_disease_base_eat(can_eat=True)

    def sync_disease_to_not_eat(self):
        self._sync_disease_base_eat(can_eat=False)

    def sync_disease_to_way(self):
        self._sync_disease_to_base(end_label=self.labels.WAY,type=self.relations.TRANSMIT)

    def sync_prevent_to_disease(self):
        self._sync_base_to_disease(start_label=self.labels.PREVENT,type=self.relations.PREVENT)

    def sync_check_to_disease(self):
        self._sync_base_to_disease(start_label=self.labels.CHECK,type=self.relations.CHECK)

    def sync_treat_to_disease(self):
        self._sync_base_to_disease(start_label=self.labels.TREAT,type=self.relations.TREAT)

    def sync_disease_to_people(self):
        self._sync_disease_to_base(end_label=self.labels.PEOPLE,type=self.relations.COMMON_ON)

    def sync_disease_to_duration(self):
        self._sync_disease_to_base(end_label=self.labels.DURATION,type=self.relations.TREAT_DURATION)

if __name__=="__main__":
    table_sync=Table_sync()

    # table_sync.sync_disease()
    # table_sync.sync_department()
    # table_sync.sync_acompany()
    # table_sync.sync_symptom()
    # table_sync.sync_cause()
    # table_sync.sync_drug()
    table_sync.sync_food()
    # table_sync.sync_way()
    # table_sync.sync_prevent()
    # table_sync.sync_check()
    # table_sync.sync_treat()
    # table_sync.sync_people()
    # table_sync.sync_duration()

    # table_sync.sync_disease_to_acompany()
    # table_sync.sync_disease_to_department()
    # table_sync.sync_disease_to_symptom()
    # table_sync.sync_cause_to_disease()
    # table_sync.sync_disease_to_drug()
    # table_sync.sync_disease_to_eat()
    # table_sync.sync_disease_to_not_eat()
    # table_sync.sync_disease_to_way()
    # table_sync.sync_prevent_to_disease()
    # table_sync.sync_check_to_disease()
    # table_sync.sync_treat_to_disease()
    # table_sync.sync_disease_to_people()
    # table_sync.sync_disease_to_duration()