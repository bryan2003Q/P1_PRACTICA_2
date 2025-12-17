import scrapy
import pandas as pd 
class EjercicioScrapySpider(scrapy.Spider):
    name = "ejercicio_scrapy"
    allowed_domains = ["en.wikipedia.org"]
    start_urls = ["https://en.wikipedia.org/wiki/List_of_countries_by_population_(United_Nations)"]

   
        

    def parse(self, response):
        tables = response.css ("table.wikitable")
        dfs=[]
        
        for table in tables:
            df=pd.read_html(table.get())[0]
            dfs.append(df)
            
            
        tabla_unificada = pd.concat(dfs, ignore_index=True)
        tabla_unificada.to_excel("poblacion_paises.xlsx", index=False) 
        self.log("Datos guardados en poblacion_paises.xlsx")



