/**
 * TruthLens AI - Frontend Application Controller
 * Phase 6: Connects the frontend to the FastAPI ML backend.
 */

document.addEventListener('DOMContentLoaded', () => {
  const analyzeForm = document.getElementById('analyzeForm');
  const demoOutputSection = document.getElementById('demoOutputSection');
  const useSampleBtn = document.getElementById('useSampleBtn');

  // Populate sample news on click
  if (useSampleBtn) {
    useSampleBtn.addEventListener('click', () => {
      const headlineInput = document.getElementById('headlineInput');
      const articleInput = document.getElementById('articleInput');
      const urlInput = document.getElementById('urlInput');

      if (headlineInput) {
        headlineInput.value = 'SHOCKING: Secret Miracle Cure Suppressed by Mainstream Media!';
      }
      if (articleInput) {
        articleInput.value = 'Sources confirm an unbelievable miracle cure was hidden for decades. Experts say this unbelievable breakthrough changes everything immediately without any medical side effects! Share this viral secret now before it gets taken down by government censors!';
      }
      if (urlInput) {
        urlInput.value = 'https://unverified-viral-news-daily.org/article/9928';
      }
    });
  }

  // Backend API URL (same-origin relative endpoint for single-server deployment)
  const API_URL = (window.location.protocol.startsWith('http'))
    ? '/api/analyze'
    : 'http://127.0.0.1:8080/api/analyze';

  if (!analyzeForm) {
    console.warn('Analyze form not found.');
    return;
  }

  analyzeForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    const headline =
      document.getElementById('headlineInput')?.value.trim() || '';

    const articleText =
      document.getElementById('articleInput')?.value.trim() || '';

    const url =
      document.getElementById('urlInput')?.value.trim() || '';

    // Validate input
    if (!headline && !articleText) {
      alert('Please enter at least a headline or article text to analyze.');
      return;
    }

    // Show the result section
    if (demoOutputSection) {
      demoOutputSection.style.display = 'block';
      demoOutputSection.scrollIntoView({ behavior: 'smooth' });
    }

    try {
      // Send article to FastAPI
      const response = await fetch(API_URL, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          headline: headline,
          text: articleText,
          url: url
        })
      });

      // Handle API errors
      if (!response.ok) {
        if (response.status === 400) {
          try {
            const errData = await response.json();
            alert(errData.detail || 'Validation error: Please check your input.');
          } catch (e) {
            alert('Please check your input (at least 3 words required for headline/text).');
          }
          return;
        }
        throw new Error(`API request failed: ${response.status}`);
      }

      const result = await response.json();

      console.log('TruthLens API Response:', result);

      // Display the real prediction
      displayAnalysisResult(result);

    } catch (error) {
      console.error('TruthLens API Error:', error);

      alert(
        'Unable to connect to the TruthLens AI backend.\n\n' +
        'Make sure the FastAPI server is running on http://127.0.0.1:8080'
      );
    }
  });

  /**
   * Display the result returned by FastAPI.
   */
  function displayAnalysisResult(result) {
    // 1. Update Result Badge
    const resultStatusBadge = document.getElementById('resultStatusBadge');
    if (resultStatusBadge) {
      resultStatusBadge.textContent = '⚡ Live AI Analysis Result';
      resultStatusBadge.style.background = 'rgba(99, 102, 241, 0.2)';
      resultStatusBadge.style.borderColor = 'var(--accent-primary)';
      resultStatusBadge.style.color = '#a5b4fc';
    }

    const isFake = result.prediction === 'LIKELY FAKE';
    const confidence = result.confidence || 0;

    // 2. Update Prediction Pill
    const predictionPill = document.getElementById('predictionPill');
    const predictionText = document.getElementById('predictionText');
    if (predictionPill && predictionText) {
      if (isFake) {
        predictionPill.className = 'prediction-pill pill-fake';
        predictionText.textContent = '🚨 LIKELY FAKE';
      } else {
        predictionPill.className = 'prediction-pill pill-real';
        predictionText.textContent = '🛡️ LIKELY REAL';
      }
    }

    // 3. Update Status Text
    const statusText = document.getElementById('statusText');
    if (statusText) {
      if (isFake) {
        statusText.textContent = 'Needs Verification';
        statusText.style.color = 'var(--color-high-risk)';
      } else {
        statusText.textContent = 'Verified / Low Risk';
        statusText.style.color = 'var(--color-low-risk)';
      }
    }

    // 4. Update Confidence
    const confidenceValue = document.getElementById('confidenceValue');
    if (confidenceValue) {
      confidenceValue.textContent = `${Number(confidence).toFixed(2)}%`;
    }

    // 5. Update Assessment / Risk Score
    const trustScoreValue = document.getElementById('trustScoreValue');
    if (trustScoreValue) {
      const scoreVal = result.risk_score !== undefined ? result.risk_score : result.trust_score;
      if (scoreVal !== null && scoreVal !== undefined) {
        trustScoreValue.innerHTML = `${scoreVal}<span style="font-size: 0.9rem; color: var(--text-muted);">/100</span>`;
        if (result.risk_level === 'HIGH') {
          trustScoreValue.style.color = 'var(--color-high-risk)';
        } else if (result.risk_level === 'MEDIUM') {
          trustScoreValue.style.color = 'var(--color-med-risk)';
        } else {
          trustScoreValue.style.color = 'var(--color-low-risk)';
        }
      }
    }

    // 6. Update Risk Level
    const riskLevelValue = document.getElementById('riskLevelValue');
    if (riskLevelValue) {
      const level = result.risk_level || (isFake ? 'HIGH' : 'LOW');
      riskLevelValue.textContent = level;
      if (level === 'HIGH') {
        riskLevelValue.style.color = 'var(--color-high-risk)';
      } else if (level === 'MEDIUM') {
        riskLevelValue.style.color = 'var(--color-med-risk)';
      } else {
        riskLevelValue.style.color = 'var(--color-low-risk)';
      }
    }

    // 7. Update Risk Meter Fill & Labels
    const riskMeterValueText = document.getElementById('riskMeterValueText');
    const riskMeterFill = document.getElementById('riskMeterFill');
    if (riskMeterValueText && riskMeterFill) {
      const riskIndex = result.risk_score !== undefined ? Math.round(result.risk_score) : (isFake ? Math.round(confidence) : Math.round(100 - confidence));
      const riskCategory = result.risk_level || (riskIndex >= 65 ? 'HIGH' : (riskIndex >= 35 ? 'MEDIUM' : 'LOW'));
      let riskColor = 'var(--color-low-risk)';

      if (riskCategory === 'HIGH') {
        riskColor = 'var(--color-high-risk)';
      } else if (riskCategory === 'MEDIUM') {
        riskColor = 'var(--color-med-risk)';
      }

      riskMeterValueText.textContent = `${riskIndex} / 100 (${riskCategory})`;
      riskMeterValueText.style.color = riskColor;
      riskMeterFill.style.width = `${riskIndex}%`;
    }

    // 8. Update Source Information
    const sourceDomain = document.getElementById('sourceDomain');
    const sourceStatus = document.getElementById('sourceStatus');
    const sourceBadge = document.getElementById('sourceBadge');
    const sourceExplanation = document.getElementById('sourceExplanation');
    if (result.source_information) {
      if (sourceDomain) {
        sourceDomain.textContent = result.source_information.domain || 'No URL Provided';
      }
      if (sourceStatus) {
        sourceStatus.textContent = result.source_information.status || '';
      }
      if (sourceExplanation) {
        const educationalDisclaimer = '\n\nNote: Source credibility is an additional signal, not proof that an article is true or false.';
        sourceExplanation.textContent = (result.source_information.explanation || '') + educationalDisclaimer;
      }
      if (sourceBadge) {
        const category = result.source_information.category;
        if (category === 'Known Trusted Source') {
          sourceBadge.textContent = 'TRUSTED SOURCE';
          sourceBadge.style.color = '#a7f3d0';
          sourceBadge.style.background = 'rgba(16, 185, 129, 0.2)';
          sourceBadge.style.borderColor = 'var(--color-low-risk)';
        } else if (category === 'Known Low-Trust Source') {
          sourceBadge.textContent = 'LOW-TRUST SOURCE';
          sourceBadge.style.color = '#fca5a5';
          sourceBadge.style.background = 'rgba(239, 68, 68, 0.2)';
          sourceBadge.style.borderColor = 'var(--color-high-risk)';
        } else if (category === 'No URL Provided') {
          sourceBadge.textContent = 'NO URL PROVIDED';
          sourceBadge.style.color = 'var(--text-muted)';
          sourceBadge.style.background = 'rgba(255, 255, 255, 0.05)';
          sourceBadge.style.borderColor = 'var(--border-color)';
        } else {
          // Unknown Source
          sourceBadge.textContent = 'UNKNOWN SOURCE';
          sourceBadge.style.color = '#fcd34d';
          sourceBadge.style.background = 'rgba(245, 158, 11, 0.2)';
          sourceBadge.style.borderColor = 'var(--color-med-risk)';
        }
      }
    }

    // 9. Update AI Estimate Value
    const aiScoreValue = document.getElementById('aiScoreValue');
    const aiCategoryValue = document.getElementById('aiCategoryValue');
    const aiExplanationText = document.getElementById('aiExplanationText');
    const aiSignalsList = document.getElementById('aiSignalsList');

    if (result.ai_generation_estimate) {
      const aiEst = result.ai_generation_estimate;
      const currentLang = localStorage.getItem('truthlens_lang') || 'en';
      
      // Update Score
      if (aiScoreValue) {
        aiScoreValue.textContent = `${aiEst.score}/100`;
      }

      // Update Category with translated string
      if (aiCategoryValue) {
        const catKey = 'ai_cat_' + aiEst.category.toLowerCase();
        const translatedCat = (translations[currentLang] && translations[currentLang][catKey]) || aiEst.category;
        aiCategoryValue.textContent = translatedCat;

        // Visual pill colors based on category
        if (aiEst.category === 'STRONG_AI_PATTERNS') {
          aiCategoryValue.style.background = 'rgba(239, 68, 68, 0.2)';
          aiCategoryValue.style.color = '#fca5a5';
        } else if (aiEst.category === 'POSSIBLY_AI') {
          aiCategoryValue.style.background = 'rgba(245, 158, 11, 0.2)';
          aiCategoryValue.style.color = '#fcd34d';
        } else if (aiEst.category === 'INSUFFICIENT_TEXT') {
          aiCategoryValue.style.background = 'rgba(255, 255, 255, 0.05)';
          aiCategoryValue.style.color = 'var(--text-muted)';
        } else {
          aiCategoryValue.style.background = 'rgba(16, 185, 129, 0.2)';
          aiCategoryValue.style.color = '#a7f3d0';
        }
      }

      // Update Explanation with translated string
      if (aiExplanationText) {
        const explKey = aiEst.explanation;
        const translatedExpl = (translations[currentLang] && translations[currentLang][explKey]) || aiEst.explanation;
        aiExplanationText.textContent = translatedExpl;
      }

      // Update Signals
      if (aiSignalsList) {
        aiSignalsList.innerHTML = '';
        if (aiEst.detected_signals && aiEst.detected_signals.length > 0) {
          aiEst.detected_signals.forEach(sigKey => {
            const li = document.createElement('li');
            li.style.marginBottom = '0.25rem';
            const translatedSig = (translations[currentLang] && translations[currentLang][sigKey]) || sigKey;
            li.textContent = translatedSig;
            aiSignalsList.appendChild(li);
          });
        } else {
          const li = document.createElement('li');
          li.style.listStyleType = 'none';
          li.style.color = 'var(--text-muted)';
          
          let noSignalsText = "No clear AI-like patterns detected.";
          if (currentLang === 'ta') {
            noSignalsText = "தெளிவான AI-போன்ற வடிவங்கள் எதுவும் கண்டறியப்படவில்லை.";
          } else if (currentLang === 'hi') {
            noSignalsText = "कोई स्पष्ट AI-जैसे पैटर्न नहीं पाए गए।";
          }
          li.textContent = noSignalsText;
          aiSignalsList.appendChild(li);
        }
      }
    }

    // 10. Update Why Flagged Signals list
    const signalsList = document.getElementById('signalsList');
    if (signalsList) {
      signalsList.innerHTML = '';
      if (result.signals && result.signals.length > 0) {
        result.signals.forEach(signal => {
          const li = document.createElement('li');
          const isFakeSignal = signal.includes('FAKE');
          
          li.className = isFakeSignal ? 'flagged-item danger' : 'flagged-item';
          if (!isFakeSignal) {
            li.style.borderLeft = '4px solid var(--color-low-risk)';
          }
          li.style.paddingLeft = '0.75rem';
          li.style.marginBottom = '0.75rem';
          
          const iconSpan = document.createElement('span');
          iconSpan.textContent = isFakeSignal ? '⚠️' : '🛡️';
          
          const textDiv = document.createElement('div');
          textDiv.innerHTML = signal;
          
          li.appendChild(iconSpan);
          li.appendChild(textDiv);
          signalsList.appendChild(li);
        });
      } else {
        const li = document.createElement('li');
        li.className = 'flagged-item';
        li.innerHTML = '<span>ℹ️</span><div>No significant linguistic signals detected.</div>';
        signalsList.appendChild(li);
      }
    }

    // 11. Update Important Words Cloud
    const wordsCloud = document.getElementById('wordsCloud');
    if (wordsCloud) {
      wordsCloud.innerHTML = '';
      if (result.important_words && result.important_words.length > 0) {
        result.important_words.forEach(item => {
          const span = document.createElement('span');
          const isFakeWord = item.type === 'fake';
          span.className = isFakeWord ? 'word-tag fake-signal' : 'word-tag real-signal';
          
          const sign = isFakeWord ? '+' : '';
          span.textContent = `${item.word} (${sign}${item.score.toFixed(2)})`;
          span.title = item.explanation || '';
          span.style.cursor = 'help';
          
          wordsCloud.appendChild(span);
        });
      } else {
        wordsCloud.innerHTML = '<span style="color: var(--text-muted); font-size: 0.85rem;">No word signals detected above standard threshold.</span>';
      }
    }

    // 12. Update Suspicious and Influential Phrasing Highlight Box
    const highlightBox = document.getElementById('highlightBox');
    if (highlightBox) {
      const headlineVal = document.getElementById('headlineInput')?.value.trim() || '';
      const articleVal = document.getElementById('articleInput')?.value.trim() || '';
      
      const escapeHtml = (str) => {
        return str
          .replace(/&/g, '&amp;')
          .replace(/</g, '&lt;')
          .replace(/>/g, '&gt;')
          .replace(/"/g, '&quot;')
          .replace(/'/g, '&#039;');
      };
      
      let combinedHtml = '';
      if (headlineVal && articleVal) {
        combinedHtml = `<strong>${escapeHtml(headlineVal)}</strong><br><br>${escapeHtml(articleVal)}`;
      } else {
        combinedHtml = escapeHtml(headlineVal || articleVal);
      }
      
      if (result.important_words && result.important_words.length > 0) {
        // Sort by word length descending so we don't break multi-word tokens
        const sortedWords = [...result.important_words].sort((a, b) => b.word.length - a.word.length);
        
        sortedWords.forEach(item => {
          const word = item.word;
          if (!word || word.trim() === '') return;
          
          // Escape word for regex
          const escaped = word.replace(/[-\/\\^$*+?.()|[\]{}]/g, '\\$&');
          const regex = new RegExp(`\\b(${escaped})\\b`, 'gi');
          
          const sign = item.score > 0 ? '+' : '';
          const tooltip = `Linguistic signal influencing model assessment (${sign}${item.score.toFixed(2)} contribution towards ${item.type.toUpperCase()})`;
          
          if (item.type === 'fake') {
            combinedHtml = combinedHtml.replace(regex, (match) => {
              return `<mark class="hl-suspicious" title="${tooltip}">${match}</mark>`;
            });
          } else {
            combinedHtml = combinedHtml.replace(regex, (match) => {
              return `<mark style="background: rgba(16, 185, 129, 0.25); color: #d1fae5; border-bottom: 2px solid var(--color-low-risk); padding: 0.1rem 0.3rem; border-radius: 3px; cursor: help;" title="${tooltip}">${match}</mark>`;
            });
          }
        });
      }
      
      highlightBox.innerHTML = combinedHtml;
    }

    // 13. Update Verification Message
    const verificationMessage = document.getElementById('verificationMessage');
    if (verificationMessage && result.verification_message) {
      verificationMessage.textContent = result.verification_message;
      if (result.risk_level === 'HIGH') {
        verificationMessage.style.background = 'rgba(239, 68, 68, 0.15)';
        verificationMessage.style.borderLeft = '4px solid var(--color-high-risk)';
        verificationMessage.style.color = '#fecaca';
      } else if (result.risk_level === 'MEDIUM') {
        verificationMessage.style.background = 'rgba(245, 158, 11, 0.15)';
        verificationMessage.style.borderLeft = '4px solid var(--color-med-risk)';
        verificationMessage.style.color = '#fef3c7';
      } else {
        verificationMessage.style.background = 'rgba(16, 185, 129, 0.15)';
        verificationMessage.style.borderLeft = '4px solid var(--color-low-risk)';
        verificationMessage.style.color = '#d1fae5';
      }
    }

    // Save result in window object for language switching re-renders
    window.lastAnalysisResult = result;

    // Make result section visible
    if (demoOutputSection) {
      demoOutputSection.style.display = 'block';
    }
  }

  // Handle re-render on language changed event
  window.addEventListener('languageChanged', () => {
    if (window.lastAnalysisResult) {
      displayAnalysisResult(window.lastAnalysisResult);
    }
  });
});