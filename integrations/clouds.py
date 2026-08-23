class CloudProvider:
    def __init__(self,name): self.name=name
    def capabilities(self): return {'provider':self.name,'read_metrics':True,'read_cost':True,'mutations':False,'mode':'adapter'}

AWS=CloudProvider('AWS'); AZURE=CloudProvider('Azure'); GCP=CloudProvider('GCP')
