/**
 * d-tech Employer Onboarding Portal - Frontend (React + Tailwind)
 * Job posting builder, accommodation calculator, candidate browser, ROI dashboard
 */

import React, { useState } from 'react';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import * as z from 'zod';
import axios from 'axios';
import { LineChart, Line, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';

// ============================================================================
// TYPE DEFINITIONS & VALIDATION
// ============================================================================

const jobPostingSchema = z.object({
  job_title: z.string().min(5),
  job_description: z.string().min(50),
  location: z.string().min(2),
  employment_type: z.enum(['full_time', 'part_time', 'contract']),
  salary_min: z.number().min(0),
  salary_max: z.number().min(0),
  accessibility_budget: z.number().min(0),
  open_to_disabled_workers: z.boolean(),
  preferred_disability_types: z.array(z.string()).optional(),
});

type JobPostingFormData = z.infer<typeof jobPostingSchema>;

// ============================================================================
// JOB POSTING BUILDER COMPONENT
// ============================================================================

const JobPostingBuilder: React.FC<{ onJobCreated: (jobId: string) => void }> = ({ onJobCreated }) => {
  const [step, setStep] = useState(1);
  const [jobCarvingAnalysis, setJobCarvingAnalysis] = useState(null);
  
  const { register, handleSubmit, watch, formState: { errors } } = useForm<JobPostingFormData>({
    resolver: zodResolver(jobPostingSchema),
    defaultValues: {
      open_to_disabled_workers: true,
      employment_type: 'full_time',
    }
  });
  
  const jobDescription = watch('job_description');
  const openToDisabled = watch('open_to_disabled_workers');
  
  const onSubmit = async (data: JobPostingFormData) => {
    try {
      const response = await axios.post('/api/v1/jobs', data, {
        headers: { 'Authorization': `Bearer ${localStorage.getItem('token')}` }
      });
      onJobCreated(response.data.job_id);
    } catch (error) {
      alert('Error creating job: ' + error.message);
    }
  };
  
  const analyzeJobCarving = async () => {
    if (!jobDescription) return;
    try {
      const response = await axios.post('/api/v1/job-carving/analyze', {
        job_description: jobDescription,
        job_title: watch('job_title')
      });
      setJobCarvingAnalysis(response.data);
    } catch (error) {
      console.error('Job carving analysis failed');
    }
  };
  
  return (
    <div className="max-w-2xl mx-auto p-6 bg-white rounded-lg shadow">
      <div className="flex justify-between mb-6">
        {[1, 2, 3, 4].map(s => (
          <div key={s} className={`w-1/4 h-2 mx-1 rounded ${step >= s ? 'bg-blue-500' : 'bg-gray-300'}`} />
        ))}
      </div>
      
      <form onSubmit={handleSubmit(onSubmit)}>
        {/* Step 1: Job Basics */}
        {step === 1 && (
          <div className="space-y-4">
            <h2 className="text-2xl font-bold">Job Basics</h2>
            
            <div>
              <label className="block text-sm font-medium">Job Title *</label>
              <input {...register('job_title')} className="w-full border rounded px-3 py-2" placeholder="e.g., Senior Python Developer" />
              {errors.job_title && <span className="text-red-500">{errors.job_title.message}</span>}
            </div>
            
            <div>
              <label className="block text-sm font-medium">Job Description *</label>
              <textarea {...register('job_description')} className="w-full border rounded px-3 py-2 h-32" placeholder="Describe the role..." />
              {errors.job_description && <span className="text-red-500">{errors.job_description.message}</span>}
            </div>
            
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium">Location *</label>
                <input {...register('location')} className="w-full border rounded px-3 py-2" placeholder="e.g., Berlin" />
              </div>
              <div>
                <label className="block text-sm font-medium">Employment Type *</label>
                <select {...register('employment_type')} className="w-full border rounded px-3 py-2">
                  <option value="full_time">Full-time</option>
                  <option value="part_time">Part-time</option>
                  <option value="contract">Contract</option>
                </select>
              </div>
            </div>
            
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium">Salary Min (€) *</label>
                <input {...register('salary_min', { valueAsNumber: true })} className="w-full border rounded px-3 py-2" type="number" />
              </div>
              <div>
                <label className="block text-sm font-medium">Salary Max (€) *</label>
                <input {...register('salary_max', { valueAsNumber: true })} className="w-full border rounded px-3 py-2" type="number" />
              </div>
            </div>
          </div>
        )}
        
        {/* Step 2: Accessibility Setup */}
        {step === 2 && (
          <div className="space-y-4">
            <h2 className="text-2xl font-bold">Accessibility & Accommodations</h2>
            
            <div className="bg-blue-50 p-4 rounded">
              <p className="text-sm"><strong>AI Suggestion:</strong> This job description contains...</p>
            </div>
            
            <div>
              <label className="flex items-center">
                <input {...register('open_to_disabled_workers')} type="checkbox" className="mr-2" />
                <span className="text-sm font-medium">Open to hiring disabled workers?</span>
              </label>
            </div>
            
            {openToDisabled && (
              <div>
                <label className="block text-sm font-medium">Accommodation Budget (€/month)</label>
                <input {...register('accessibility_budget', { valueAsNumber: true })} className="w-full border rounded px-3 py-2" type="number" placeholder="0" />
                <p className="text-xs text-gray-500 mt-1">Leave blank for automatic estimation</p>
              </div>
            )}
            
            <div>
              <button type="button" onClick={analyzeJobCarving} className="text-blue-500 underline text-sm">
                Analyze job carving opportunity
              </button>
              {jobCarvingAnalysis && (
                <div className="mt-2 p-3 bg-green-50 rounded text-sm">
                  <p><strong>✓ Carving eligible:</strong> This role can be split into {jobCarvingAnalysis.components?.length || 2} positions</p>
                </div>
              )}
            </div>
          </div>
        )}
        
        {/* Step 3: Matching Preferences */}
        {step === 3 && (
          <div className="space-y-4">
            <h2 className="text-2xl font-bold">Matching Preferences</h2>
            
            <div>
              <label className="block text-sm font-medium mb-2">Which disability types welcome? (optional)</label>
              <div className="space-y-2">
                {['deaf', 'mobility', 'blind', 'mental_health', 'adhd'].map(type => (
                  <label key={type} className="flex items-center">
                    <input type="checkbox" value={type} {...register('preferred_disability_types')} className="mr-2" />
                    <span className="text-sm">{type.replace('_', ' ').toUpperCase()}</span>
                  </label>
                ))}
              </div>
            </div>
            
            <div>
              <label className="flex items-center">
                <input type="checkbox" className="mr-2" />
                <span className="text-sm font-medium">Remote/flexible options available?</span>
              </label>
            </div>
          </div>
        )}
        
        {/* Step 4: Preview & Publish */}
        {step === 4 && (
          <div className="space-y-4">
            <h2 className="text-2xl font-bold">Preview & Publish</h2>
            <div className="border rounded p-4 bg-gray-50">
              <h3 className="font-bold text-lg">{watch('job_title')}</h3>
              <p className="text-sm text-gray-600 mt-2">{watch('job_description')}</p>
              <div className="mt-4 flex justify-between text-sm">
                <span><strong>Location:</strong> {watch('location')}</span>
                <span><strong>Salary:</strong> €{watch('salary_min')}-{watch('salary_max')}</span>
              </div>
            </div>
            
            <div className="bg-yellow-50 p-3 rounded text-sm border-l-4 border-yellow-400">
              <p><strong>⚠️ Accessibility Alert:</strong> This phone-based job may be inaccessible for deaf workers without video call option.</p>
            </div>
          </div>
        )}
        
        <div className="flex justify-between mt-6">
          <button type="button" onClick={() => setStep(Math.max(1, step - 1))} className="px-4 py-2 bg-gray-300 rounded hover:bg-gray-400">
            Back
          </button>
          {step < 4 && (
            <button type="button" onClick={() => setStep(step + 1)} className="px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600">
              Next
            </button>
          )}
          {step === 4 && (
            <button type="submit" className="px-4 py-2 bg-green-500 text-white rounded hover:bg-green-600">
              Publish Job
            </button>
          )}
        </div>
      </form>
    </div>
  );
};

// ============================================================================
// ACCOMMODATION CALCULATOR COMPONENT
// ============================================================================

const AccommodationCalculator: React.FC = () => {
  const [disability, setDisability] = useState('deaf');
  const [accommodations, setAccommodations] = useState([]);
  
  const calculateAccommodations = async () => {
    try {
      const response = await axios.post('/api/v1/accommodation/estimate', {
        job_id: 'demo',
        disability_type: disability,
        accommodation_preferences: []
      }, {
        headers: { 'Authorization': `Bearer ${localStorage.getItem('token')}` }
      });
      setAccommodations(response.data.accommodation_plan);
    } catch (error) {
      console.error('Error calculating accommodations');
    }
  };
  
  return (
    <div className="max-w-2xl mx-auto p-6 bg-white rounded-lg shadow">
      <h2 className="text-2xl font-bold mb-4">Accommodation Cost Calculator</h2>
      
      <div className="mb-6">
        <label className="block text-sm font-medium mb-2">Select Disability Type</label>
        <select value={disability} onChange={(e) => setDisability(e.target.value)} className="w-full border rounded px-3 py-2">
          <option value="deaf">Deaf</option>
          <option value="mobility">Mobility</option>
          <option value="blind">Blind</option>
          <option value="mental_health">Mental Health</option>
          <option value="adhd">ADHD</option>
        </select>
        <button onClick={calculateAccommodations} className="mt-3 px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600">
          Calculate Costs
        </button>
      </div>
      
      {accommodations.length > 0 && (
        <div className="space-y-3">
          <h3 className="font-bold">Accommodation Options</h3>
          {accommodations.map((acc, idx) => (
            <div key={idx} className="border rounded p-3 bg-gray-50">
              <div className="flex justify-between">
                <span className="font-medium">{acc.accommodation}</span>
                <span className="text-green-600 font-bold">€{acc.monthly_cost}/month</span>
              </div>
              <div className="text-sm text-gray-600 mt-1">
                SGB IX Subsidy: €{acc.sgb_ix_subsidy}/month | Employer Cost: €{acc.employer_responsibility}/month
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

// ============================================================================
// COMPLIANCE TRACKER COMPONENT
// ============================================================================

const ComplianceTracker: React.FC = () => {
  const [quotaData, setQuotaData] = useState(null);
  
  React.useEffect(() => {
    const fetchQuota = async () => {
      try {
        const response = await axios.get('/api/v1/compliance/quota', {
          headers: { 'Authorization': `Bearer ${localStorage.getItem('token')}` }
        });
        setQuotaData(response.data);
      } catch (error) {
        console.error('Error fetching quota data');
      }
    };
    fetchQuota();
  }, []);
  
  if (!quotaData) return <div>Loading...</div>;
  
  const data = [
    { name: 'Current', value: quotaData.current_percent },
    { name: 'Target', value: quotaData.required_percent }
  ];
  
  return (
    <div className="max-w-2xl mx-auto p-6 bg-white rounded-lg shadow">
      <h2 className="text-2xl font-bold mb-4">Disability Quota Compliance</h2>
      
      <div className="grid grid-cols-2 gap-4 mb-6">
        <div className="bg-blue-50 p-4 rounded">
          <p className="text-sm text-gray-600">Current %</p>
          <p className="text-3xl font-bold text-blue-600">{quotaData.current_percent.toFixed(1)}%</p>
        </div>
        <div className={`p-4 rounded ${quotaData.status === 'compliant' ? 'bg-green-50' : 'bg-red-50'}`}>
          <p className="text-sm text-gray-600">Status</p>
          <p className={`text-lg font-bold ${quotaData.status === 'compliant' ? 'text-green-600' : 'text-red-600'}`}>
            {quotaData.status.toUpperCase()}
          </p>
        </div>
      </div>
      
      {quotaData.gap_positions > 0 && (
        <div className="bg-red-50 p-4 rounded border-l-4 border-red-400">
          <p className="text-sm"><strong>⚠️ Penalty Risk:</strong> You have {quotaData.gap_positions} unfilled disability positions</p>
          <p className="text-lg font-bold text-red-600 mt-2">€{quotaData.monthly_penalty_cost}/month (€{quotaData.annual_penalty_cost}/year)</p>
        </div>
      )}
    </div>
  );
};

// ============================================================================
// MAIN APP COMPONENT
// ============================================================================

export const EmployerPortalApp: React.FC = () => {
  const [currentTab, setCurrentTab] = useState('dashboard');
  
  return (
    <div className="min-h-screen bg-gray-100">
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 py-6">
          <h1 className="text-3xl font-bold text-blue-600">d-tech Employer Portal</h1>
          <p className="text-gray-600">Hire disabled workers, manage accommodations, track compliance</p>
        </div>
      </header>
      
      <nav className="bg-white shadow mb-6">
        <div className="max-w-7xl mx-auto px-4 flex space-x-6">
          {[
            { id: 'dashboard', label: 'Dashboard' },
            { id: 'post-job', label: 'Post Job' },
            { id: 'calculator', label: 'Accommodation Calculator' },
            { id: 'compliance', label: 'Compliance' }
          ].map(tab => (
            <button
              key={tab.id}
              onClick={() => setCurrentTab(tab.id)}
              className={`py-3 px-4 border-b-2 font-medium text-sm ${
                currentTab === tab.id ? 'border-blue-500 text-blue-600' : 'border-transparent text-gray-600 hover:text-gray-900'
              }`}
            >
              {tab.label}
            </button>
          ))}
        </div>
      </nav>
      
      <main className="max-w-7xl mx-auto px-4 py-6">
        {currentTab === 'dashboard' && <div className="bg-white p-6 rounded-lg shadow">Dashboard Coming Soon</div>}
        {currentTab === 'post-job' && <JobPostingBuilder onJobCreated={(id) => alert(`Job created: ${id}`)} />}
        {currentTab === 'calculator' && <AccommodationCalculator />}
        {currentTab === 'compliance' && <ComplianceTracker />}
      </main>
    </div>
  );
};

export default EmployerPortalApp;
