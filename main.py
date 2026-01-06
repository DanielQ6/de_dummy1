'''######################
0. IMPORT SECTION
######################'''

#import requests
from bs4 import BeautifulSoup
import config as cfg
import pandas as pd
import re

'''######################
1. CLASSES
######################'''

class etl_layer:

    def __init__(self, data, data_src_type):
        self.data = data
        self.data_src_type = data_src_type
    
    def execute(self):
        raise NotImplementedError('Execute from class instance')

class etl_data_load(etl_layer):
    
    def execute(self):
        
        print(f'Loading data from: {self.data}')
        
        if self.data_src_type == 'html':
            with open(self.data, encoding = 'utf8') as fp:
                webpage = fp.read()
            soup = BeautifulSoup(webpage, 'html.parser')
            return soup
        
        elif self.data_src_type == 'csv':
            df = pd.read_csv(self.data)
            return df
        
        else:
            return 0

# class etl_data_clean(etl_layer):
    
#     def execute(self):



'''######################
2. MAIN
######################'''

if __name__ == '__main__': #global variable, execute only if module is invoked as a script (shouldn't run if its imported in another script)

    #load data
    loader = etl_data_load(cfg.data, cfg.html_str)
    loader_data = loader.execute()
    print(loader_data)



