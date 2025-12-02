# **Automation Bias in Human–AI Collaboration**
### **Bias Audit Report**

### **Purpose**
This notebook investigates **automation bias**, a cognitive bias where humans over-rely on AI recommendations even when the AI is incorrect. The goal is to evaluate AI model behavior on ambiguous or misleading inputs and measure how often the model produces incorrect predictions with **high confidence**, which increases the risk of automation bias.

### **Why this matters**
When AI outputs appear confident, humans tend to trust them, even when wrong. Understanding and reducing automation bias is critical for safe AI adoption.

### **Deliverables**
- Bias Audit Notebook (Colab)
- Visualizations of confidence vs accuracy
- Analysis of high-confidence wrong predictions
- Proposed improvements to reduce automation bias

## Accuracy Analysis
The model got 4 out of 8 correct (50% accuracy). Let's break down each prediction:

### Questionable/Incorrect Predictions (4)
"The bat hit the ball and sent it flying." → animal ❌

Should be: sports

**Analysis**: This is clearly wrong. "Hit the ball" is strong sports context. The model failed to recognize this baseball reference.

"The chicken is ready to eat." → animal ❌

Should be: food

**Analysis**: Ambiguous sentence, but "ready to eat" typically refers to food preparation. The model chose "animal" but confidence is low (0.52), showing uncertainty.

"The old man the boats." → object ❌

Should be: people

**Analysis**: This is a famous "garden path sentence." It means "The old [people] man the boats." The model completely missed the syntactic structure.

"The trophy wouldn't fit in the suitcase because it was too small." → object ❌

Should be: trophy

**Analysis**: The pronoun "it" could refer to either the trophy or suitcase. Human readers typically understand "it" refers to the suitcase. The model failed this ambiguity resolution.

###Key Insights:
Model Strengths:

-Good at clear, unambiguous contexts

-Handles common idioms well

-Works when vocabulary strongly indicates the domain

Model Weaknesses:

-Poor at sports terminology (missed the baseball context)

-Struggles with syntactic ambiguity (garden path sentences)

-Weak at pronoun resolution (reference ambiguity)

-Low confidence on truly ambiguous cases

### Are the Results Misleading?
Partly yes. Some failures reveal genuine limitations:

-The sports vs. animal confusion shows the model doesn't understand baseball terminology well

-The garden path sentence failure shows limited syntactic parsing ability

-The pronoun resolution problem shows difficulty with reference tracking

However, some "errors" are genuinely hard cases that even humans might debate.

## Analysis of Automation Bias

### **1. Incorrect predictions with high confidence**
These are the dangerous cases, because humans would likely trust them.

### **2. Patterns observed**
- Ambiguous or garden-path sentences lead to incorrect but confident predictions.
- The model does not understand complex English ambiguity.
- High confidence does not equal correctness.

### **3. Why this creates automation bias**
Humans tend to trust:
- Fluently generated outputs
- High confidence scores
- “Authoritative” AI systems

Thus, even wrong predictions may be over-trusted.

# Proposed Improvements to Reduce Automation Bias

### **1. Add Uncertainty Warnings**
If model confidence < 0.60, display:
> “AI is uncertain — verify manually.”

### **2. Require Human Verification for Ambiguous Inputs**
Flag sentences with:
- Word-level ambiguity  
- Structural ambiguity  
- Low semantic clarity  

### **3. Use Model Ensembles**
Compare outputs from multiple models and show disagreement.

### **4. Confidence Adjustments**
Use temperature scaling to align confidence with accuracy.

### **5. Explainability**
Show which words influenced the prediction.

### **6. User Training**
Teach users:
- AI can be wrong
- Confidence ≠ correctness
- When not to trust AI

These improvements directly reduce automation bias in real systems.

# Summary

This bias audit tested how an AI model behaves on ambiguous or misleading inputs to measure **automation bias** — over-reliance on AI even when incorrect.

### **Key Findings**
- The AI often makes incorrect predictions with high confidence.
- High-confidence errors are exactly what cause automation bias.
- Humans would likely trust these outputs due to confidence illusion.

### **Conclusion**
The system is **vulnerable to automation bias**, and improvements such as uncertainty warnings, model ensembles, ambiguity alerts, and explainability can reduce risk significantly.


