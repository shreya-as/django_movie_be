class RegionRouter:

    def db_for_read(self, model, **hints):
        region = hints.get("region")
        if region == " europe":
            return "europe"
        elif region=="america":
            return "america"
        return "default"
    

    def db_for_write(self,model,**hints):
        return self.db_for_read(model, **hints)