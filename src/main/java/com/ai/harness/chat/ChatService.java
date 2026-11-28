package com.ai.harness.chat;
import org.springframework.stereotype.Service;

import com.ai.harness.llm.LlmProvider;

@Service
public class ChatService {

    private final LlmProvider llmProvider;

    public ChatService(LlmProvider llmProvider) {
        this.llmProvider = llmProvider;
    }
    
    public String sendMessage(String message) {
        return llmProvider.generate(message);
    }
}
