# Engineering Ticket: Search and Filter Items

**Time limit:** 60 minutes

**Repository:** https://github.com/fastapi/full-stack-fastapi-template

## Background

Our application allows users to create, view, edit and delete items through a dashboard.

As users accumulate more items, navigating through the existing paginated list becomes increasingly inconvenient.

A customer has requested the ability to quickly find relevant items without manually navigating through multiple pages.

## Business request

> We need a search functionality on the Items dashboard. Users should be able to find items by entering part of their title or description.
>
> Search should work across all items that the user is authorized to access, rather than only the items displayed on the current page.
>
> The search experience should remain compatible with the existing pagination functionality.

## Acceptance criteria

1. Users can search for items by title or description.
2. Search supports case-insensitive partial matching.
3. Search results respect existing user permissions.
4. Pagination continues to work correctly with filtered results. 
5. Users can clear their search and return to the normal item list.
6. Existing item management functionality remains unaffected.
7. Appropriate automated tests are added or updated.

## Constraints

- Preserve existing application architecture and conventions where appropriate.
- Maintain backward compatibility with existing API consumers.
- Avoid unrelated refactoring and unnecessary dependencies.
- Consider relevant edge cases and realistic usage.
- Clarify any unclear requirements before making consequential assumptions.

## AI assistance

You are encouraged to use AI coding tools throughout this exercise.

You may choose your own models, reasoning effort, agents and development workflow.

Be prepared to explain your choices, including how you manage context, delegate tasks and control unnecessary token consumption.

## Expected deliverables

By the end of the session:

- A working implementation.
- Relevant automated tests.
- Evidence of verification.
- A brief explanation of technical decisions and trade-offs.
- Any remaining limitations or unfinished work. 

You are not expected to build a perfect production-ready search platform. Prioritize correctness, appropriate scope and maintainability within the time limit.