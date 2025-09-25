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
             MERGE (:{self.labels.FOOD}{{id:item.id,name:item.name}})
             """
        res=self.processor.get_eat()
        self.neo4j_writer.writeBatchCustomNodes(cypher=cypher,batch=res)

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


    def _sync_disease_to_base(self,end_label,type,res):
        start_label=self.labels.DISEASE
        self.neo4j_writer.writeRelations(start_label,end_label,type,"disease_id","id",res)


    def _sync_base_to_disease(self,start_label,type,res):
        end_label=self.labels.DISEASE
        self.neo4j_writer.writeRelations(start_label,end_label,type,"id","disease_id",res)


    def sync_disease_to_acompany(self):
        self._sync_disease_to_base(end_label=self.labels.ACOMPANY,type=self.relations.ACOMPANY,res=self.processor.get_acompany())


    def sync_disease_to_department(self):
        self._sync_disease_to_base(end_label=self.labels.DEPARTMENT,type=self.relations.BELONG,res=self.processor.get_department_name())

    def sync_disease_to_symptom(self):
        self._sync_disease_to_base(end_label=self.labels.SYMPTOM,type=self.relations.HAVE,res=self.processor.get_symptom())

    def sync_cause_to_disease(self):
        self._sync_base_to_disease(start_label=self.labels.CAUSE,type=self.relations.CAUSE,res=self.processor.get_cause())

    def sync_disease_to_drug(self):
        self._sync_disease_to_base(end_label=self.labels.DRUG,type=self.relations.COMMON_USE,res=self.processor.get_drug())


    def _sync_disease_base_eat(self,can_eat):
        start_label = self.labels.DISEASE
        end_label = self.labels.FOOD
        type=self.relations.EAT if can_eat else self.relations.NOT_EAT
        self.neo4j_writer.writeRelations(start_label, end_label, type, start_id="disease_id",end_id="id",res=self.processor.get_eat(),is_food_type=True)

    def sync_disease_to_eat(self):
        self._sync_disease_base_eat(can_eat=True)

    def sync_disease_to_not_eat(self):
        self._sync_disease_base_eat(can_eat=False)

    def sync_disease_to_way(self):
        self._sync_disease_to_base(end_label=self.labels.WAY,type=self.relations.TRANSMIT,res=self.processor.get_way())

    def sync_prevent_to_disease(self):
        self._sync_base_to_disease(start_label=self.labels.PREVENT,type=self.relations.PREVENT,res=self.processor.get_prevent())

    def sync_check_to_disease(self):
        self._sync_base_to_disease(start_label=self.labels.CHECK,type=self.relations.CHECK,res=self.processor.get_check())

    def sync_treat_to_disease(self):
        self._sync_base_to_disease(start_label=self.labels.TREAT,type=self.relations.TREAT,res=self.processor.get_treat())

    def sync_disease_to_people(self):
        self._sync_disease_to_base(end_label=self.labels.PEOPLE,type=self.relations.COMMON_ON,res=self.processor.get_people())

    def sync_disease_to_duration(self):
        self._sync_disease_to_base(end_label=self.labels.DURATION,type=self.relations.TREAT_DURATION,res=self.processor.get_duration())

if __name__=="__main__":
    table_sync=Table_sync()

    table_sync.sync_disease()
    table_sync.sync_department()
    table_sync.sync_acompany()
    table_sync.sync_symptom()
    table_sync.sync_cause()
    table_sync.sync_drug()
    table_sync.sync_food()
    table_sync.sync_way()
    table_sync.sync_prevent()
    table_sync.sync_check()
    table_sync.sync_treat()
    table_sync.sync_people()
    table_sync.sync_duration()

    table_sync.sync_disease_to_acompany()
    table_sync.sync_disease_to_department()
    table_sync.sync_disease_to_symptom()
    table_sync.sync_cause_to_disease()
    table_sync.sync_disease_to_drug()
    table_sync.sync_disease_to_eat()
    table_sync.sync_disease_to_not_eat()
    table_sync.sync_disease_to_way()
    table_sync.sync_prevent_to_disease()
    table_sync.sync_check_to_disease()
    table_sync.sync_treat_to_disease()
    table_sync.sync_disease_to_people()
    table_sync.sync_disease_to_duration()