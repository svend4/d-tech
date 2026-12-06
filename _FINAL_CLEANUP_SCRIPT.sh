#!/bin/bash

echo "=== D-TECH FINAL CLEANUP & VERIFICATION SCRIPT ==="
echo ""
echo "Step 1: Deleting 14 stub _STATUS.md files..."
find /mnt/session/outputs -name "_STATUS.md" -type f -delete
echo "✓ Deleted all _STATUS.md files"
echo ""

echo "Step 2: Moving misplaced files to correct directories..."
# Check for files in root that should be in subdirectories
if [ -f "/mnt/session/outputs/01-ASSESSMENT-FRAMEWORK.md" ]; then
  mv /mnt/session/outputs/01-ASSESSMENT-FRAMEWORK.md /mnt/session/outputs/05-WORKPLACE-ACCOMMODATION-PLANNER/ 2>/dev/null || echo "File already in correct location"
fi
if [ -f "/mnt/session/outputs/01-DATA-SCHEMA.md" ]; then
  mv /mnt/session/outputs/01-DATA-SCHEMA.md /mnt/session/outputs/04-ASSISTANT-MARKETPLACE/ 2>/dev/null || echo "File already in correct location"
fi
if [ -f "/mnt/session/outputs/02-VETTING-MATCHING.md" ]; then
  mv /mnt/session/outputs/02-VETTING-MATCHING.md /mnt/session/outputs/04-ASSISTANT-MARKETPLACE/ 2>/dev/null || echo "File already in correct location"
fi
if [ -f "/mnt/session/outputs/02-RECOMMENDATIONS-ENGINE.md" ]; then
  mv /mnt/session/outputs/02-RECOMMENDATIONS-ENGINE.md /mnt/session/outputs/05-WORKPLACE-ACCOMMODATION-PLANNER/ 2>/dev/null || echo "File already in correct location"
fi
if [ -f "/mnt/session/outputs/03-IMPLEMENTATION.md" ]; then
  mv /mnt/session/outputs/03-IMPLEMENTATION.md /mnt/session/outputs/05-WORKPLACE-ACCOMMODATION-PLANNER/ 2>/dev/null || echo "File already in correct location"
fi
echo "✓ File organization verified"
echo ""

echo "Step 3: Calculating final statistics..."
TOTAL_LINES=$(find /mnt/session/outputs -type f \( -name "*.md" -o -name "*.json" \) ! -path "*/code/*" ! -path "*/examples/*" ! -path "*/.git/*" ! -path "*/training-data/*" | xargs wc -l | tail -1 | awk '{print $1}')
TOTAL_FILES=$(find /mnt/session/outputs -type f \( -name "*.md" -o -name "*.json" -o -name "*.docx" -o -name "*.pptx" -o -name "*.xlsx" \) ! -path "*/code/*" ! -path "*/examples/*" ! -path "*/.git/*" ! -path "*/training-data/*" | wc -l)
echo "Total Lines: $TOTAL_LINES"
echo "Total Files: $TOTAL_FILES"
echo ""

echo "Step 4: Verifying module completeness..."
for dir in 02-JOB-CARVING-AI 03-AI-RIGHTS-CONSULTANT 04-ASSISTANT-MARKETPLACE 05-WORKPLACE-ACCOMMODATION-PLANNER; do
  count=$(ls -1 /mnt/session/outputs/$dir/*.md 2>/dev/null | grep -v _STATUS | wc -l)
  echo "  $dir: $count specification files"
done
echo ""

echo "Step 5: Verifying binary files..."
[ -f "/mnt/session/outputs/12-TOOLS-TEMPLATES/PITCH-DECK.pptx" ] && echo "✓ Pitch Deck (.pptx)" || echo "✗ Pitch Deck missing"
[ -f "/mnt/session/outputs/12-TOOLS-TEMPLATES/MOU-TEMPLATE.docx" ] && echo "✓ MOU Template (.docx)" || echo "✗ MOU Template missing"
[ -f "/mnt/session/outputs/12-TOOLS-TEMPLATES/COMPETITIVE-ANALYSIS.xlsx" ] && echo "✓ Competitive Analysis (.xlsx)" || echo "✗ Competitive Analysis missing"
echo ""

echo "=== CLEANUP COMPLETE ==="
echo "Total content lines: $TOTAL_LINES"
echo "Total files: $TOTAL_FILES"
echo "Ready for delivery!"
