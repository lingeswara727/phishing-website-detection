# Viva Questions and Answers

## Q1: What is phishing?
A1: Phishing is a cyber attack where fake websites or emails trick users into revealing sensitive information like passwords or bank details.

## Q2: Why did you choose URL-based features?
A2: URL-based features are easy to extract and useful for an internship project because they show how phishing sites often use suspicious patterns without needing page content.

## Q3: Which machine learning model did you use?
A3: I used a `RandomForestClassifier` because it works well with mixed numerical features and can handle simple classification tasks without too much tuning.

## Q4: How does the model decide if a URL is phishing?
A4: The model uses patterns such as long URLs, `@` symbols, missing HTTPS, many dots or hyphens, suspicious words, and IP addresses in the host.

## Q5: How do you evaluate the model?
A5: I split the data using `train_test_split` and used `accuracy_score` to measure how often the model predicts the correct label on the test set.

## Q6: What are the limitations of this project?
A6: The dataset is small and synthetic, the model is only URL-based, and it cannot inspect page content or SSL certificates. It is a learning demo, not a production-grade phishing detector.

## Q7: How can this project be improved?
A7: Use a larger real dataset, add more advanced features, include domain age checks, and deploy with proper security controls.
