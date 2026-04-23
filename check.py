import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns 

# reading the dataset
df=pd.read_csv(r"student_lifestyle_performance_dataset.csv")
print(df.head())
print(df.info())
df.dropna(inplace=True)  # dropping rows with missing values

#plotting the line graph to visualize the relationship between sleep hours and stress levels
sns.regplot(x='Sleep_Hours', y='Stress_Level_1_to_10', data=df, scatter_kws={'alpha':0.5})
plt.xlabel('Sleep Hours')
plt.ylabel('Stress Level')
plt.title('Stress Level by Sleep Hours')
plt.savefig('stress_level_by_sleep_hours.png')  # Save the plot as an image file
plt.show()

#creating a heatmap to visualize the correlation between different variables in the dataset
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm')
plt.savefig('correlation_heatmap.png', dpi=300, bbox_inches='tight')  # Save the heatmap as an image file
plt.show()
print("Remarks: The scatter plot shows a trend where higher sleep hours are associated with lower stress levels. \n" \
"Though, the graph is not perfectly linear, it suggests that there might be other factors influencing stress levels, and further analysis would be needed to confirm any causal relationship. \n" \
"It is observed that there is accumulation of data points in certain regions, indicating that most students have similar sleep patterns. \n" \
"The heatmap reveals the correlation between different variables in the dataset. \n" \
"The heatmap shows a moderate negative correlation between sleep hours and stress levels, verifying the trend observed in the scatter plot. \n" \
"Let us get started with more detailed analysis for stress levels in students." )

# grouping the data by branch and calculating the average stress level for each branch
branch_stress = df.groupby('Branch')['Stress_Level_1_to_10'].mean()

# plotting a bar graph to visualize the average stress level for each branch
plt.bar(branch_stress.index, branch_stress.values)
plt.xlabel('Branch')
plt.ylabel('Average Stress Level')
plt.title('Average Stress Level by Branch')
plt.savefig('average_stress_level_by_branch.png')  # Save the bar graph as an image file
plt.show()

print("Remarks: The bar graph shows the average stress level for each branch. \n" \
"The graph indicated that for all branches, the average stress is almost similar, with a slight increase in ECE branch and slight decrease in IT branch. \n" \
"This suggests that the branch of study may not be a significant factor influencing stress levels among students, and other factors such as sleep hours, study hours, and social media usage may play a more significant role in determining stress levels. \n" \
"Further analysis would be needed to confirm any causal relationship between branch of study and stress levels.")

# creating a bar graph to visualize the average stress level for different types of accommodation
sns.barplot(x='Residence', y='Stress_Level_1_to_10', data=df)
plt.xlabel('Residence')
plt.ylabel('Average Stress Level')
plt.title('Average Stress Level by Residence')
plt.savefig('average_stress_level_by_residence.png')  # Save the bar graph as an image file
plt.show()

print("Remarks: The bar graph shows the average stress level for different types of accommodation. \n"
      "The graph is relatively similar for all types of accommodation, with a slight increase in stress levels for students living in hostels and a slight decrease for those living at home. \n" 
      "Students residing at home tend to show slightly lower stress levels compared to hostellers. This difference may be influenced by external factors such as a more comfortable living environment or family support; however, further analysis would be required to confirm these causes. \n"   
      "But still, the difference is not significant enough to draw any strong conclusions, and other factors such as sleep hours, study hours, and social media usage may play a more significant role in determining stress levels. \n" 
      "Further analysis would be needed to confirm any causal relationship between type of accommodation and stress levels. \n")