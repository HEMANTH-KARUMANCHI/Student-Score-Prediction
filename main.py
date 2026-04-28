import pandas as pd

# Load the data
data=pd.read_csv("venv/data/students_score.csv")
print(data)

# Visualization
import matplotlib.pyplot as plt
plt.scatter(data["Hours"],data["Marks"])
plt.show()

# Prepare the data
x=data[["Hours"]]
y=data["Marks"]

# train-test split
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)

# train the model
from sklearn.linear_model import LinearRegression
model=LinearRegression()
model.fit(x_train,y_train)

# model parameters
print("Slope: ",model.coef_)
print("Intercept: ",model.intercept_)


# predict the model
y_pred=model.predict(x_test)
print("predicted values: ",y_pred)


#compare results
comparison=pd.DataFrame({"Actual: ":y_test,"predicted: ":y_pred})
print(comparison)


# Evaluate the model
from sklearn.metrics import mean_absolute_error, mean_squared_error
print("Mean Absolute Error: ",mean_absolute_error(y_test,y_pred))
print("Mean Squared Error: ",mean_squared_error(y_test,y_pred))


# Regression line
plt.scatter(x,y,color="blue")
plt.plot(x,model.predict(x),color="red")
plt.show()
