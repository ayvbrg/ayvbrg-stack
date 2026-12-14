# Exa recipe

Search and fetch the web through the global `exa` server, after the [server check](../SKILL.md#server-check). Both `web_search_exa` and `web_fetch_exa` must be listed. The credential is `EXA_API_KEY`.

1. Search with a natural-language description of the ideal result. Start with 8 results and expand only when coverage is inadequate:

   ```bash
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" call exa.web_search_exa \
     --args '{"query":"official release notes for the requested feature","numResults":8}' \
     --output json
   ```

2. When search excerpts do not support the answer, fetch the strongest URLs rather than every result, batching related ones:

   ```bash
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" call exa.web_fetch_exa \
     --args '{"urls":["https://example.com/page"],"maxCharacters":20000}' \
     --output json
   ```

3. Answer from retrieved evidence, preferring primary sources for technical, legal, medical, financial or product claims, and link the pages behind each time-sensitive or externally verifiable claim.

**Complete when:** the answer is supported by retrieved pages, distinguishes source facts from inference, and includes direct links for material claims.
