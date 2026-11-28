
package com.ai.harness.llm;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Component;

import com.google.genai.Client;
import com.google.genai.types.GenerateContentResponse;

@Component
public class GeminiProvider implements LlmProvider {

    private final Client client;
    private final String model;

    public GeminiProvider(
            Client client,
            @Value("${gemini.model}") String model) {
        this.client = client;
        this.model = model;
    }

    @Override
    public String generate(String prompt) {
        GenerateContentResponse response =
                client.models.generateContent(model, prompt, null);

        return response.text();
    }
}
