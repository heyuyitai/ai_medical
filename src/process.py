from xml.sax.handler import all_properties

from datasets import load_dataset

from configuration import config


class Processor:
    def __init__(self):
        self.knowledge_graph = load_dataset("json",data_files=str(config.DATA_DIR/'knowledge_graph'/'medical_kg.jsonl'))['train'].to_pandas()
        self.cmeie_v2=load_dataset("json",data_files=str(config.DATA_DIR/'annotated_data'/'CmeIE-V2.jsonl'))['train'].to_pandas()

    def get_disease_name_and_desc(self):
        ans=[]
        names=self.knowledge_graph['name']
        descs=self.knowledge_graph['desc']
        for index,(name,desc) in enumerate(zip(names,descs)):
            ans.append({
                "id":index,
                "name":name,
                "desc":desc
            })
        return ans

    def _get_base_name(self,label,is_list=True,property_name="name"):
        ans=[]
        all_properties_list=[]
        properties=self.knowledge_graph[label]
        for index,property_data in enumerate(properties):
            if is_list:
                for property in property_data:
                    if property not in all_properties_list:
                        all_properties_list.append(property)
                        ans.append({
                            "id":all_properties_list.index(property),
                            "disease_id":index,
                            property_name:property
                        })
            else:
                if property_data not in all_properties_list:
                    all_properties_list.append(property_data)
                    ans.append({
                        "id": all_properties_list.index(property_data),
                        "disease_id": index,
                        property_name: property_data
                    })

        return ans

    def get_department_name(self):
        ans=self._get_base_name("department")
        return ans

    def get_acompany(self):
        ans=self._get_base_name("acompany")
        print(ans)
        return ans

    def get_symptom(self):
        ans=self._get_base_name("symptom")
        print(ans)
        return ans
    def get_cause(self):
        ans=self._get_base_name("cause",is_list=False,property_name="desc")
        print(ans)
        return ans

    def get_drug(self):
        ans=self._get_base_name("drug")
        print(ans)
        return ans

    def get_eat(self):
        ans = []
        all_properties_list = []
        eats = self.knowledge_graph["eat"]
        not_eats=self.knowledge_graph['not_eat']
        for index, (eat_list,not_eat_list) in enumerate(zip(eats,not_eats)):
            for eat in eat_list:
                if eat not in all_properties_list:
                    all_properties_list.append(eat)
                    ans.append({
                        "id": all_properties_list.index(eat),
                        "disease_id": index,
                        "name": eat,
                        "can_eat":True
                    })
            for not_eat in not_eat_list:
                if not_eat not in all_properties_list:
                    all_properties_list.append(not_eat)
                ans.append({
                    "id": all_properties_list.index(not_eat),
                    "disease_id": index,
                    "name": not_eat,
                    "can_eat":False
                })
        print(len(ans))
        return ans

    def get_way(self):
        ans=self._get_base_name("way",is_list=False)
        print(ans)
        return ans

    def get_prevent(self):
        ans=self._get_base_name("prevent",is_list=False,property_name="desc")
        print(ans)
        return ans

    def get_check(self):
        ans=self._get_base_name("check")
        print(ans)
        return ans

    def get_treat(self):
        ans=self._get_base_name("treat")
        print(ans)
        return ans

    def get_people(self):
        ans=self._get_base_name("people",is_list=False)
        print(ans)
        return ans

    def get_duration(self):
        ans=self._get_base_name("duration",is_list=False)
        print(ans)
        return ans



if __name__=="__main__":
    processor=Processor()
    # processor.get_disease_name_and_desc()
    # processor.get_department_name()
    # processor.get_acompany()
    # processor.get_symptom()
    # processor.get_cause()
    # processor.get_drug()
    # processor.get_eat()
    # processor.get_way()
    # processor.get_prevent()
    # processor.get_check()
    # processor.get_treat()
    # processor.get_people()
    # processor.get_duration()