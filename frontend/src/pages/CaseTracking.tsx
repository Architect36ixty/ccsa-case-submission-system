import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { ArrowLeft, Clock, User, FileText, MessageSquare, AlertCircle, CheckCircle } from 'lucide-react';
import { caseService } from '../services/api';

interface CaseDetail {
  id: string;
  case_number: string;
  title: string;
  description: string;
  status: string;
  case_type: string;
  priority: string;
  submission_date: string;
  assigned_to_name?: string;
  requires_urgent_attention: boolean;
}

interface CaseNote {
  id: string;
  content: string;
  created_by_name: string;
  created_at: string;
  is_internal: boolean;
}

const CaseTracking: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const [caseDetail, setCaseDetail] = useState<CaseDetail | null>(null);
  const [notes, setNotes] = useState<CaseNote[]>([]);
  const [loading, setLoading] = useState(true);
  const [newNote, setNewNote] = useState('');

  useEffect(() => {
    if (id) {
      loadCaseDetail();
      loadCaseNotes();
    }
  }, [id]);

  const loadCaseDetail = async () => {
    try {
      const response = await caseService.getCase(id!);
      setCaseDetail(response);
    } catch (error) {
      console.error('Failed to load case:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadCaseNotes = async () => {
    try {
      const response = await caseService.getCaseNotes(id!);
      // Filter out internal notes for public view
      setNotes(response.filter((note: CaseNote) => !note.is_internal));
    } catch (error) {
      console.error('Failed to load notes:', error);
    }
  };

  const handleAddNote = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newNote.trim()) return;

    try {
      await caseService.addCaseNote(id!, newNote, false);
      setNewNote('');
      loadCaseNotes();
    } catch (error) {
      console.error('Failed to add note:', error);
    }
  };

  const getStatusColor = (status: string) => {
    const colors: Record<string, string> = {
      submitted: 'bg-yellow-100 text-yellow-800',
      assigned: 'bg-blue-100 text-blue-800',
      investigating: 'bg-purple-100 text-purple-800',
      resolved: 'bg-green-100 text-green-800',
      closed: 'bg-gray-100 text-gray-800',
      escalated: 'bg-red-100 text-red-800',
    };
    return colors[status] || 'bg-gray-100 text-gray-800';
  };

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'resolved':
        return <CheckCircle className="h-5 w-5 text-green-500" />;
      case 'escalated':
        return <AlertCircle className="h-5 w-5 text-red-500" />;
      default:
        return <Clock className="h-5 w-5 text-blue-500" />;
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
      </div>
    );
  }

  if (!caseDetail) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <AlertCircle className="mx-auto h-12 w-12 text-red-400" />
          <h3 className="mt-2 text-lg font-medium text-gray-900">Case not found</h3>
          <Link to="/dashboard" className="mt-4 text-blue-600 hover:text-blue-500">
            Return to Dashboard
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        {/* Back Button */}
        <Link
          to="/dashboard"
          className="inline-flex items-center text-sm text-gray-500 hover:text-gray-700 mb-6"
        >
          <ArrowLeft className="h-4 w-4 mr-1" />
          Back to Dashboard
        </Link>

        {/* Case Header */}
        <div className="bg-white shadow rounded-lg mb-6">
          <div className="px-6 py-4 border-b border-gray-200">
            <div className="flex items-center justify-between">
              <div>
                <h1 className="text-2xl font-bold text-gray-900">
                  {caseDetail.case_number}
                </h1>
                <p className="mt-1 text-sm text-gray-500">{caseDetail.title}</p>
              </div>
              <div className="flex items-center space-x-2">
                {getStatusIcon(caseDetail.status)}
                <span className={`px-3 py-1 rounded-full text-sm font-medium ${getStatusColor(caseDetail.status)}`}>
                  {caseDetail.status}
                </span>
                {caseDetail.requires_urgent_attention && (
                  <span className="px-3 py-1 rounded-full text-sm font-medium bg-red-100 text-red-800">
                    Urgent
                  </span>
                )}
              </div>
            </div>
          </div>

          <div className="px-6 py-4 grid grid-cols-1 md:grid-cols-3 gap-4">
            <div>
              <span className="text-sm font-medium text-gray-500">Case Type</span>
              <p className="text-sm text-gray-900 capitalize">{caseDetail.case_type}</p>
            </div>
            <div>
              <span className="text-sm font-medium text-gray-500">Priority</span>
              <p className="text-sm text-gray-900 capitalize">{caseDetail.priority}</p>
            </div>
            <div>
              <span className="text-sm font-medium text-gray-500">Submitted</span>
              <p className="text-sm text-gray-900">
                {new Date(caseDetail.submission_date).toLocaleDateString()}
              </p>
            </div>
            {caseDetail.assigned_to_name && (
              <div>
                <span className="text-sm font-medium text-gray-500">Assigned To</span>
                <p className="text-sm text-gray-900 flex items-center">
                  <User className="h-4 w-4 mr-1" />
                  {caseDetail.assigned_to_name}
                </p>
              </div>
            )}
          </div>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Case Description */}
          <div className="lg:col-span-2 space-y-6">
            <div className="bg-white shadow rounded-lg">
              <div className="px-6 py-4 border-b border-gray-200">
                <h3 className="text-lg font-medium text-gray-900 flex items-center">
                  <FileText className="h-5 w-5 mr-2" />
                  Description
                </h3>
              </div>
              <div className="px-6 py-4">
                <p className="text-sm text-gray-700 whitespace-pre-wrap">
                  {caseDetail.description}
                </p>
              </div>
            </div>

            {/* Notes Section */}
            <div className="bg-white shadow rounded-lg">
              <div className="px-6 py-4 border-b border-gray-200">
                <h3 className="text-lg font-medium text-gray-900 flex items-center">
                  <MessageSquare className="h-5 w-5 mr-2" />
                  Case Notes
                </h3>
              </div>
              <div className="px-6 py-4">
                {notes.length === 0 ? (
                  <p className="text-sm text-gray-500 text-center py-4">
                    No notes available yet.
                  </p>
                ) : (
                  <div className="space-y-4">
                    {notes.map((note) => (
                      <div key={note.id} className="bg-gray-50 p-4 rounded-lg">
                        <div className="flex items-center justify-between mb-2">
                          <span className="text-sm font-medium text-gray-900">
                            {note.created_by_name}
                          </span>
                          <span className="text-xs text-gray-500">
                            {new Date(note.created_at).toLocaleDateString()}
                          </span>
                        </div>
                        <p className="text-sm text-gray-700">{note.content}</p>
                      </div>
                    ))}
                  </div>
                )}

                {/* Add Note Form */}
                <form onSubmit={handleAddNote} className="mt-6">
                  <div>
                    <label htmlFor="note" className="block text-sm font-medium text-gray-700">
                      Add a note
                    </label>
                    <textarea
                      id="note"
                      rows={3}
                      value={newNote}
                      onChange={(e) => setNewNote(e.target.value)}
                      className="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-blue-500 focus:border-blue-500 sm:text-sm border px-3 py-2"
                      placeholder="Enter your message..."
                    />
                  </div>
                  <div className="mt-3">
                    <button
                      type="submit"
                      disabled={!newNote.trim()}
                      className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 disabled:opacity-50"
                    >
                      Add Note
                    </button>
                  </div>
                </form>
              </div>
            </div>
          </div>

          {/* Status Timeline */}
          <div className="bg-white shadow rounded-lg h-fit">
            <div className="px-6 py-4 border-b border-gray-200">
              <h3 className="text-lg font-medium text-gray-900">Status Timeline</h3>
            </div>
            <div className="px-6 py-4">
              <div className="space-y-4">
                <div className="flex items-start">
                  <div className="flex-shrink-0">
                    <CheckCircle className="h-5 w-5 text-green-500" />
                  </div>
                  <div className="ml-3">
                    <p className="text-sm font-medium text-gray-900">Case Submitted</p>
                    <p className="text-xs text-gray-500">
                      {new Date(caseDetail.submission_date).toLocaleDateString()}
                    </p>
                  </div>
                </div>
                {caseDetail.assigned_to_name && (
                  <div className="flex items-start">
                    <div className="flex-shrink-0">
                      <User className="h-5 w-5 text-blue-500" />
                    </div>
                    <div className="ml-3">
                      <p className="text-sm font-medium text-gray-900">Assigned</p>
                      <p className="text-xs text-gray-500">Case assigned to {caseDetail.assigned_to_name}</p>
                    </div>
                  </div>
                )}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default CaseTracking;
