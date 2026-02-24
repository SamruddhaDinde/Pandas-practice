from matplotlib import pyplot as plt
import numpy as np
import pandas as pd
from collections import Counter
import csv

plt.style.use("ggplot")

# this is to read data using CSV module
#with open('data.csv') as csv_file:
 #   csv_reader = csv.DictReader(csv_file)

data = pd.read_csv('data.csv')
ids=data['Responder_id']
lang_responses= data['LanguagesWorkedWith']
language_counter = Counter()

for response in lang_responses:
    language_counter.update(response.split(';'))

  #  row = next(csv_reader)
   # print(row['LanguagesWorkedWith'].split(';'))

languages =[]
popularity =[]

for item in language_counter.most_common(15):
    languages.append(item[0])
    popularity.append(item[1])
# This is to have a descending order of languages
languages.reverse()
popularity.reverse()
plt.barh(languages, popularity)
#print(languages)
#print(popularity)

#print(language_counter)
#print(language_counter.most_common(10))

plt.ylabel('Languages')
plt.xlabel('Popularity')
plt.title('Most Popular languages')

plt.tight_layout()
plt.show()


