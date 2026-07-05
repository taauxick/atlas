import { Header } from "@/components/layout/header";
import { Card, CardContent } from "@/components/ui/card";

export default function SettingsPage() {
  return (
    <>
      <Header title="Settings" description="Organization and account configuration" />
      <main className="flex flex-1 justify-center overflow-y-auto p-6">
        <Card className="w-full max-w-lg">
          <CardContent className="py-12 text-center">
            <p className="text-sm text-muted">
              Supabase Auth, RBAC, and organization settings will be configured
              here.
            </p>
          </CardContent>
        </Card>
      </main>
    </>
  );
}
