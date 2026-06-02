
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


# print(df["EDUCATION"] == 0))

is_marriage_or_ed_empty = (df["EDUCATION"] == 0) | (df["MARRIAGE"] == 0)
empty_val_rows = df.loc[is_marriage_or_ed_empty]

has_no_empty = (df["EDUCATION"] != 0) & (df["MARRIAGE"] != 0)

non_empty = df.loc[has_no_empty]

print(f"{len(non_empty)} rows are not empty")
print(non_empty)

no_empty_val_rows = df.loc[is_marriage_or_ed_empty]

# print(f"total w/ empty vals: {len(empty_val_rows)}")
#
# print(empty_val_rows)
#
# print(df.head())


# import matplotlib.pyplot as plt
# from ucimlrepo import fetch_ucirepo
#
# # fetch dataset 
# default_of_credit_card_clients = fetch_ucirepo(id=350) 
#
# assert(default_of_credit_card_clients is not None)
# assert(default_of_credit_card_clients.data is not None)
#
# # data (as pandas dataframes) 
# x = default_of_credit_card_clients.data.features 
# y = default_of_credit_card_clients.data.targets 
#
# print(x.head())
  
# # metadata 
# print(default_of_credit_card_clients.metadata) 
#
# # variable information 
# print(default_of_credit_card_clients.variables) 
#
# fig, ax = plt.subplots()
#
# fruits = ['apple', 'blueberry', 'cherry', 'orange']
# counts = [40, 100, 30, 55]
# bar_labels = ['red', 'blue', '_red', 'orange']
# bar_colors = ['tab:red', 'tab:blue', 'tab:red', 'tab:orange']
#
# ax.bar(fruits, counts, label=bar_labels, color=bar_colors)
#
# ax.set_ylabel('fruit supply')
# ax.set_title('Fruit supply by kind and color')
# ax.legend(title='Fruit color')
#
# plt.show()
