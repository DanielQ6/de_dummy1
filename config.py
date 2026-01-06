
import os

file_path = os.path.realpath(__file__) #script absolute path
file_directory = os.path.dirname(file_path) #script directory

html_str = 'html'
csv_str = 'csv'

file_ext = '.htm'
file_nm = f'\\personas-desaparecidas-adultas{file_ext}'

# file_ext = '.csv'
# file_nm = f'\\test{file_ext}'

data = f'{file_directory}{file_nm}'

