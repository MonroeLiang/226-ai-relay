// 226·AI · Node.js streaming example
//
// Usage:
//   npm install openai
//   RELAY_API_KEY=sk-... node streaming.mjs

import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://api.226-ai.com/v1",
  apiKey: process.env.RELAY_API_KEY,
});

const stream = await client.chat.completions.create({
  model: "claude-sonnet-4-6",
  messages: [{ role: "user", content: "Explain quicksort in 3 sentences." }],
  max_tokens: 256,
  stream: true,
});

process.stdout.write("response: ");
for await (const chunk of stream) {
  const delta = chunk.choices[0]?.delta?.content;
  if (delta) process.stdout.write(delta);
}
console.log();
