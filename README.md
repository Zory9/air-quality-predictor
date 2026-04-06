# Air Quality Prediction using Decision Tree Regressor

This project focuses on traning a model to predict air quality parameters ($NO, NO_2, O_3, PM_{10}$) based on meteorological data ($Temperature, Pressure, Humidity$) using the Decision Tree Regressor algorithm.

## Decision Tree Regressor

This project uses the Decision Tree Regressor, which works by partitioning the data into smaller subsets while simultaneously developing an associated decision tree.

The model splits the data based on feature values to minimize the variance within each cluster. Predictions are made by averaging the values of the target variables in the leaf nodes.

### Hyperparameter Optimization

To ensure maximum accuracy, a Grid Search was performed, which is an optimization technique that automates the process of tuning a model. 

Instead of manually picking parameters, we define a grid of potential values for each hyperparameter. Then, the model is evaluated for every possible combination, ensuring that the mathematically optimal configuration for the specific dataset is found.

The following parameters were evaluated:
* `max_depth`(Values: 5, 10, None)&mdash;A depth of **10** was selected to prevent overfitting while maintaining high predictive power.
* `min_samples_leaf`(Values: 1, 5, 20)&mdash;Increasing this to **20** significantly improved model stability.
* `criterion`&mdash;Compared `squared_error`, `friedman_mse`, and `absolute_error`. As a result, `squared_error` was selected since it produced the highest accuracy with an R² score of **0.2620**.
* `max_features`&mdash;Using all available features (value of `None`) turned out to be the most effective approach.

## Implementation and Project Structure

- `data_processing.py`&mdash;Script that handles the initial data preparation. It loads the raw dataset, selects the relevant features (AirTemp, Press, UMR) and targets (NO, NO2, O3, PM10), and performs the initial preprocessing.
2. `train_model.py`&mdash;Script that splits the data into training and testing sets, applies `RobustScaler` to handle outliers in environmental data, executes the Grid Search to find optimal parameters, trains the final model and saves `model.joblib` and `scaler.joblib`.
3. `gui_app.py`&mdash;Script that implements GUI built with Tkinter. It allows users to input real-time weather data and receive forecasts about air quality using the saved model.

## Results and Conclusion

The systematic Grid Search allowed for a fine-tuned model that balances complexity and reliability. While meteorological data provides a solid foundation for predicting $O_3$ and $PM_{10}$, the results suggest that additional features (like traffic flow) could further enhance the prediction of Nitrogen oxides.