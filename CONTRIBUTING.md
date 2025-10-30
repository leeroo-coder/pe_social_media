# Contributing to PE Social Media

Thank you for your interest in contributing to the PE Social Media project! This document provides guidelines and instructions for contributing.

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/pe_social_media.git
   cd pe_social_media
   ```
3. **Set up the development environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   playwright install chromium
   ```
4. **Configure environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

## Development Workflow

### 1. Create a Feature Branch

```bash
git checkout -b feature/your-feature-name
```

Use descriptive branch names:
- `feature/add-linkedin-enrichment`
- `bugfix/fix-parser-cache`
- `docs/update-readme`

### 2. Make Your Changes

- Write clean, readable code
- Follow existing code style and conventions
- Add docstrings to functions and classes
- Keep functions focused and modular

### 3. Test Your Changes

```bash
# Run tests (when available)
pytest

# Test specific functionality
python main.py scrape https://example.com/portfolio
```

### 4. Commit Your Changes

Use clear, descriptive commit messages:

```bash
git add .
git commit -m "Add LinkedIn profile enrichment feature"
```

**Commit Message Format**:
```
<type>: <subject>

<body>

<footer>
```

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Example**:
```
feat: Add LinkedIn profile enrichment

- Implement LinkedIn API integration
- Add profile data parsing
- Update CompanyData model with LinkedIn fields

Closes #123
```

### 5. Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub with:
- Clear title and description
- Reference to related issues
- Screenshots/examples if applicable

## Code Style Guidelines

### Python Style

- Follow PEP 8 style guide
- Use type hints for function parameters and returns
- Maximum line length: 100 characters
- Use meaningful variable names

**Good**:
```python
async def scrape_portfolio_page(url: str, max_retries: int = 3) -> List[CompanyData]:
    """
    Scrape a portfolio page and extract company data.
    
    Args:
        url: Target portfolio page URL
        max_retries: Maximum number of retry attempts
    
    Returns:
        List of extracted CompanyData objects
    """
    pass
```

**Bad**:
```python
def scrape(u, r=3):
    pass
```

### Documentation

- Add docstrings to all public functions and classes
- Use Google-style docstrings
- Include examples for complex functions
- Keep README and ARCHITECTURE.md up to date

### Error Handling

- Use specific exception types
- Provide helpful error messages
- Log errors appropriately
- Clean up resources in finally blocks

**Example**:
```python
try:
    page = await browser_manager.new_page()
    await page.goto(url)
    results = await extract_data(page)
except TimeoutError as e:
    print(f"✗ Timeout loading {url}: {str(e)}")
    return []
except Exception as e:
    print(f"✗ Unexpected error scraping {url}: {str(e)}")
    return []
finally:
    if page:
        await page.close()
```

## Project Structure

When adding new features, follow the existing structure:

```
pe_social_media/
├── main.py                    # Entry point - add CLI commands here
├── config.py                  # Configuration - add new settings here
├── models.py                  # Data models - add new schemas here
├── src/
│   ├── orchestrator.py        # Main workflow - coordinate new features here
│   ├── browser_manager.py     # Browser management
│   ├── parser_generator.py    # Parser generation
│   ├── navigation_strategy.py # Navigation logic
│   ├── parser_cache_manager.py # Caching
│   ├── results_collector.py   # Deduplication
│   ├── aggregate_all.py       # Aggregation
│   ├── scorer.py              # Scoring
│   └── social_media_enricher/ # Enrichment modules
│       ├── crunchbase_enricher.py
│       └── google_search.py
└── tests/                     # Tests - add tests for new features
```

## Adding New Features

### Example: Adding a New Enrichment Source

1. **Create a new enricher module**:
   ```python
   # src/social_media_enricher/linkedin_enricher.py
   from models import CompanyData
   
   class LinkedInEnricher:
       async def enrich_company(self, company: CompanyData) -> dict:
           # Implementation
           pass
   ```

2. **Add configuration**:
   ```python
   # config.py
   ENABLE_LINKEDIN_ENRICHMENT = True
   LINKEDIN_API_KEY = os.getenv("LINKEDIN_API_KEY")
   ```

3. **Update models if needed**:
   ```python
   # models.py
   class LinkedInData(BaseModel):
       profile_url: Optional[str]
       follower_count: Optional[int]
   ```

4. **Integrate into pipeline**:
   ```python
   # src/orchestrator.py or main.py
   from src.social_media_enricher.linkedin_enricher import LinkedInEnricher
   
   enricher = LinkedInEnricher()
   linkedin_data = await enricher.enrich_company(company)
   ```

5. **Update documentation**:
   - Add to README.md features list
   - Document in ARCHITECTURE.md
   - Add usage examples

## Testing

### Manual Testing

Test your changes with real URLs:

```bash
# Test scraping
python main.py scrape https://example.com/portfolio

# Test full pipeline
python main.py pipeline

# Test specific components
python -c "from src.your_module import YourClass; YourClass().test_method()"
```

### Automated Testing (Future)

When test infrastructure is added:

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_parser_generator.py

# Run with coverage
pytest --cov=src tests/
```

## Pull Request Process

1. **Ensure your PR**:
   - Has a clear title and description
   - References related issues (e.g., "Fixes #123")
   - Includes tests (when test infrastructure exists)
   - Updates documentation
   - Passes all checks

2. **PR Review**:
   - Address reviewer feedback
   - Keep discussions focused and professional
   - Update your branch if needed

3. **After Approval**:
   - Squash commits if requested
   - Maintainer will merge your PR

## Reporting Issues

### Bug Reports

Include:
- Clear description of the bug
- Steps to reproduce
- Expected vs actual behavior
- Environment details (OS, Python version, etc.)
- Error messages and logs

**Template**:
```markdown
**Description**
Brief description of the bug

**Steps to Reproduce**
1. Run command X
2. Navigate to Y
3. See error

**Expected Behavior**
What should happen

**Actual Behavior**
What actually happens

**Environment**
- OS: Ubuntu 22.04
- Python: 3.10.5
- Browser: Chromium 120.0

**Error Messages**
```
Paste error messages here
```
```

### Feature Requests

Include:
- Clear description of the feature
- Use case and motivation
- Proposed implementation (if any)
- Examples of similar features

## Questions?

- Open an issue for questions
- Check existing issues and documentation first
- Be respectful and patient

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Thank You!

Your contributions make this project better for everyone. Thank you for taking the time to contribute!
