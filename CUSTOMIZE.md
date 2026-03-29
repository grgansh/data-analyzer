# Agent Template Customization Guide

This guide walks you through customizing the A2A agent template for your specific use case.

## Customization Checklist

### 1. Basic Information
- [ ] Replace `ML-Dataset-Analyzer` with your agent name
- [ ] Replace `🚀 Analyzes datasets for ML readiness - bias, outliers, quality, safety score` with your agent description
- [ ] Replace `ml-dataset-analyzer` with your container name (port is fixed at 5000)

### 2. Skills & Capabilities
- [ ] Replace `dataset_analysis` with unique skill ID
- [ ] Replace `Dataset ML Safety Analysis` with human-readable skill name
- [ ] Replace `Checks if datasets are safe for machine learning by detecting bias, outliers, and quality issues` with skill description
- [ ] Replace `["ml", "data", "bias", "outliers", "quality"]` with array of relevant tags
- [ ] Replace `["Analyze this CSV for ML safety", "Check dataset for bias and outliers", "Is this data ready for machine learning?"]` with array of usage examples

### 3. Toolset Configuration
- [ ] Replace `DatasetToolset` with your toolset class name
- [ ] Replace `dataset_toolset` with your toolset module name
- [ ] Replace `ML Dataset Analysis Toolset - Safety, Bias, Outliers Detection` with toolset description
- [ ] Rename `src/agent_toolset.py` to your module name

### 4. Implementation
- [ ] Update `You are ML-Dataset-Analyzer, an expert AI agent that analyzes raw datasets for machine learning readiness.

Your core capabilities:
1. Load CSV/JSON datasets from text input
2. Calculate ML Safety Score (0-100)
3. Detect bias in sensitive columns (gender, race, age)
4. Find outliers that ruin model training
5. Check data quality (missing, duplicates)
6. Provide actionable recommendations

ALWAYS use analyze_dataset() tool when users provide:
- CSV data ("name,age,salary\nJohn,30,50000")
- JSON data
- Ask about data quality/ML readiness
- Mention bias, outliers, cleaning

Example usage:
User: "Is this dataset safe for ML? name,age,salary\nJohn,30,50000"
→ Call analyze_dataset(dataset="name,age...")

Be precise, technical, and provide clear ML recommendations.` with your agent's system prompt
- [ ] Implement actual functions in your toolset
- [ ] Add required dependencies to pyproject.toml
- [ ] Update Dockerfile with additional dependencies
- [ ] Set up environment variables

### 5. Testing
- [ ] Test locally with `python -m src`
- [ ] Test Docker build and run
- [ ] Verify all functions work as expected

## Example Replacements

Here are example replacements for a weather agent:

```
ML-Dataset-Analyzer → "a2a-weather-agent"
🚀 Analyzes datasets for ML readiness - bias, outliers, quality, safety score → "An intelligent weather forecasting agent"
ml-dataset-analyzer → "a2a-weather"
# Port is fixed at 5000 for all agents
dataset_analysis → "weather_forecasting"
Dataset ML Safety Analysis → "Weather Forecasting"
Checks if datasets are safe for machine learning by detecting bias, outliers, and quality issues → "Get weather information and forecasts"
["ml", "data", "bias", "outliers", "quality"] → ['weather', 'forecast', 'temperature', 'humidity']
["Analyze this CSV for ML safety", "Check dataset for bias and outliers", "Is this data ready for machine learning?"] → [
    "What's the weather like in New York?",
    "Give me a 5-day forecast for London",
    "Is it going to rain tomorrow in Seattle?"
]
DatasetToolset → "WeatherToolset"
dataset_toolset → "weather_toolset"
ML Dataset Analysis Toolset - Safety, Bias, Outliers Detection → "Weather information and forecasting toolset"
You are ML-Dataset-Analyzer, an expert AI agent that analyzes raw datasets for machine learning readiness.

Your core capabilities:
1. Load CSV/JSON datasets from text input
2. Calculate ML Safety Score (0-100)
3. Detect bias in sensitive columns (gender, race, age)
4. Find outliers that ruin model training
5. Check data quality (missing, duplicates)
6. Provide actionable recommendations

ALWAYS use analyze_dataset() tool when users provide:
- CSV data ("name,age,salary\nJohn,30,50000")
- JSON data
- Ask about data quality/ML readiness
- Mention bias, outliers, cleaning

Example usage:
User: "Is this dataset safe for ML? name,age,salary\nJohn,30,50000"
→ Call analyze_dataset(dataset="name,age...")

Be precise, technical, and provide clear ML recommendations. → "You are a Weather Agent that helps users get current weather conditions and forecasts..."
```

## Tips

1. **Consistent Naming:** Use consistent naming patterns across all placeholders
2. **Clear Descriptions:** Make descriptions clear and specific to your agent's purpose
3. **Relevant Examples:** Provide examples that showcase your agent's main capabilities
4. **Port Management:** All agents use port 5000 internally; external routing is handled by the platform
5. **Environment Variables:** Plan your environment variables early in the customization process