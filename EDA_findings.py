import matplotlib.pyplot as plt

sector_weights = (sector_weights / sector_weights.sum()) * 100

plt.figure(figsize=(8,8))
colors = plt.cm.Set3(range(len(sector_weights)))

plt.pie(
    sector_weights,
    labels=sector_weights.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=colors,
    wedgeprops=dict(width=0.4)
)

plt.title("Aggregate Sector Allocation Across Equity Funds")
plt.show()


print(df.head())      # shows first 5 rows of your data
print(df.columns)     # shows the exact column names


O/p

                 Fund1       Fund2       Fund3       Fund4       Fund5  \
2024-01-01  100.408053  100.550798  100.444774   99.174346  100.149363   
2024-01-02  100.048014   99.822720  100.818122   99.486725  101.342099   
2024-01-03  101.077471  100.695036   99.675103  100.306883  101.277410   
2024-01-04   99.957925  100.301506   99.853798  101.536097  101.880505   
2024-01-05  100.491284  101.140975  101.071992  102.593466  102.752702   

                 Fund6       Fund7      Fund8       Fund9      Fund10  
2024-01-01  100.364140  100.007178  97.913522  100.160490  102.212531  
2024-01-02   99.106272  100.738559  98.503944  100.018343  102.551218  
2024-01-03   99.179146  100.811756  98.353701  101.210051  102.467500  
2024-01-04   98.328611  103.296946  98.618477  102.485441  102.315786  
2024-01-05   98.013524  102.725200  98.951084  103.418569  102.093065  
Index(['Fund1', 'Fund2', 'Fund3', 'Fund4', 'Fund5', 'Fund6', 'Fund7', 'Fund8',
       'Fund9', 'Fund10'],
      dtype='str')
