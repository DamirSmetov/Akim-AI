# AI Usage

## AI assistance for project materials

ChatGPT helped draft the pitch deck and the project documentation for market analysis, DPG alignment, and AI disclosure. The market analysis links to the product sources used for the comparison.

The pipeline figures in the pitch deck came from running the repository code on its synthetic dataset. The run used the dataset's existing category labels to demonstrate the ranking workflow.

## Machine learning in the prototype design

The classifier design uses character-level TF-IDF and logistic regression to suggest a category for each report. The proposed workflow flags predictions with confidence below 0.5 for human review.

The pipeline run demonstrated cleaning and ranking. Classifier accuracy needs a separate evaluation. The RAG assistant described in the architecture is part of the roadmap.