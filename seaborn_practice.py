# import matplotlib.pyplot as plt
# import seaborn as sns

# sns.displot([0, 1, 2, 3, 4, 5], kind='kde')
# sns.displot([0, 1, 2, 3, 4, 5], kind='ecdf')
# sns.displot([0, 1, 2, 3, 4, 5], kind='hist')

# plt.show()

# from numpy import random
# import seaborn as sns
# x = random.normal(loc=1, scale=2, size=(2, 3))
# print(x)


from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(random.normal(size=1000), kind="kde")

plt.show()