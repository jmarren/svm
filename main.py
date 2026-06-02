
import pandas

df = pandas.read_excel("~/datasets/default_of_credit_card_clients.xls",
                       header=1)

df.rename({ "default payment next month" : "DEFAULT" }, axis="columns", inplace=True)

df.drop("ID", axis=1, inplace=True) 

 
print(df.dtypes)

print(df["SEX"].unique())
print(df["EDUCATION"].unique())
print(df["MARRIAGE"].unique())

# some values for education and marriage contain missing data (zeros)
# scikit-learn support vector machines do not support missing data
# we can either delete these rows or make an educated guess as to
# their values

is_marriage_or_ed_empty = (df["EDUCATION"] == 0) | (df["MARRIAGE"] == 0)
empty_val_rows = df.loc[is_marriage_or_ed_empty]
has_no_empty = (df["EDUCATION"] != 0) & (df["MARRIAGE"] != 0)
non_empty = df.loc[has_no_empty]
no_empty_val_rows = df.loc[is_marriage_or_ed_empty]

# I want to get all unique age values

print(df["AGE"].unique())


age_distribution = df["AGE"].value_counts()

    
age_distribution.sort_index()

print(age_distribution.keys())


import matplotlib.pyplot as plt
fig, ax = plt.subplots()

ax.bar(age_distribution.index.to_list(), age_distribution.to_list())

ax.set_ylabel('number of subjects')
ax.set_title('subject distribution by age')
ax.legend(title='')

plt.show()
