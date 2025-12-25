# Module Extraction AI Agent

## Overview
This project implements an AI-powered agent that extracts structured product modules and submodules from documentation websites.

The system crawls documentation pages, cleans raw HTML content, and uses a Large Language Model (Gemini) to identify high-level modules along with detailed submodules and descriptions.

## Architecture
1. Web Crawler – collects documentation pages
2. Content Cleaner – removes navigation and irrelevant HTML
3. AI Extractor – identifies modules and submodules using Gemini
4. Consolidation Layer – normalizes overlapping concepts
5. JSON Output – produces structured, machine-readable output

## LLM Used
Google Gemini (models/gemini-2.5-flash)

## Rate Limiting Consideration
To respect free-tier API limits, submodule extraction is intentionally capped per run.  
This ensures stable execution while preserving the full agentic workflow.

## How to Run
```bash
python module_extractor.py --urls https://wordpress.org/documentation/
