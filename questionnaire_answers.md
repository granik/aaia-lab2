# Week 2 verified agent questionnaire

Name / team: Nikolay Grachev

Repository URL or source ZIP: https://github.com/granik/aaia-lab2

Local model tag and preflight result: qwen3.8:27b

Answer each in two to five clear sentences and refer to your four-minute video.
Scripted diagnostics support development; completion requires a live repair.

1. Which part of the Week 1 loop did LangGraph replace? Explain the nodes,
   message updates, routes, and what the 32-step limit guarantees.

   Answer: 
   LangGraph replaced the agentic loop that calls the model and tools. The model node adds an assistant response to the shared message history, the tools node adds tool observations, linked to the requests. Routes send tool calls to the model and final model response to verification. The 32-step limit bounds graph steps, so the agent cannot loop forever, but no guarantee for success or timeout.

2. Which boundaries do the supplied tools enforce regardless of the model's
   request? Explain both denials and why a fixed test command still needs review.

   Answer:
   The tools only read visible files inside the root folder, and they only edit orders/pricing.py. They reject filepaths outside the root and reject all edits when the old text is missing or appears more than once. The test tool runs one fixed command, but a person must review the resulting code and approve it because running tests executes the already edited code.

3. How does your verification node distinguish a final response from verified
   completion? Explain failed/denied tests and an edit after a passing test.
   Identify one incomplete result you demonstrated.

   Answer:
   A final response is only the model’s message, verified completion also needs a succeeding test result after the latest edit. A failed or denied test does not count as success, and a later edit makes an earlier passing test outdated. One incomplete result I demonstrated was a test run that was not allowed to be executed.

4. What evidence shows that the live model read, edited, and tested the service?
   State the model tag, your regression's expected business result and baseline
   failure, the final test result, and protected files you checked. What remains
   unverified?

   Answer:
   The run shows linked tool requests and observations for reading/editing files, and running the tests. I used qwen3.8:27b. My regression expected passsing all unit tests, but it failed on the original code. The final result was passing all tests, and I checked that validation, service, storage, acceptance tests, and docs stay unchanged. 
