import seaborn as sns
import matplotlib.pyplot as plt
tips = sns.load_dataset("tips")
sns.scatterplot(data=tips, x="total_bill", y="tip")
# sns.barplot(data=tips, x="day", y="total_bill")
# sns.countplot(data=tips, x="day")
# sns.histplot(data=tips, x="total_bill", bins=20)
# sns.boxplot(data=tips, x="day", y="total_bill")
# sns.violinplot(data=tips, x="day", y="total_bill")
# sns.pairplot(tips)
plt.show()


# loan_limit                    3344

# approv_in_adv                  908

# loan_purpose                   134
# rate_of_interest             36439
# Interest_rate_spread         36639
# Upfront_charges              39642
# term                            41
# Neg_ammortization              121
# property_value               15098
# income                        9150

# age                            200
# submission_of_application      200
# LTV                          15098        





   