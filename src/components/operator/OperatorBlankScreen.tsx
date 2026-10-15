import React from 'react';
import { AuthUser } from '../../types/auth';
import { OperatorInterface } from '../OperatorInterface';

interface OperatorBlankScreenProps {
  user: AuthUser | null;
  onLogout: () => void;
}

export const OperatorBlankScreen: React.FC<OperatorBlankScreenProps> = ({ user, onLogout }) => {
  return (
    <OperatorInterface user={user as any} onLogout={onLogout} />
  );
};
