# Run Code Quality Analysis

Analyze your project codebase:

```bash
/tmp/code-quality-analyzer /home/node/.openclaw/workspace
```

The analyzer outputs per-file metrics including:
- **Cyclomatic Complexity**: Number of independent code paths
- **Maintainability Index**: Composite score (0-100) based on Halstead volume, cyclomatic complexity, and lines of code
- **Duplication Rate**: Percentage of duplicated code blocks

Results are printed to stdout in a tabular format.
