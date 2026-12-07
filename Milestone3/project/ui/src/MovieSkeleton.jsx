import { Skeleton } from "@/components/ui/skeleton"

export default function MovieSkeleton() {
  return (
    <div className="bg-white p-6 rounded-lg shadow-md animate-pulse">
      <div className="flex justify-between items-start mb-2">
        <Skeleton className="h-7 w-2/5" />
        <div className="flex items-center gap-4">
          <div className="flex items-center gap-2">
            <Skeleton className="h-5 w-5 rounded-full" />
            <Skeleton className="h-5 w-10" />
          </div>
          <div className="flex items-center gap-2">
            <Skeleton className="h-5 w-5 rounded-full" />
            <Skeleton className="h-5 w-10" />
          </div>
        </div>
      </div>
      
      <div className="flex flex-wrap gap-2 mb-3">
        {[1, 2, 3].map((i) => (
          <Skeleton key={i} className="h-6 w-20" />
        ))}
      </div>
      
      <Skeleton className="h-20 w-full mb-4" />
      
      <div className="mb-4">
        <div className="flex items-center gap-2 mb-2">
          <Skeleton className="h-4 w-4" />
          <Skeleton className="h-5 w-16" />
        </div>
        <div className="flex flex-wrap gap-2">
          {[1, 2, 3, 4].map((i) => (
            <Skeleton key={i} className="h-6 w-32" />
          ))}
        </div>
      </div>
      
      <div className="flex flex-wrap gap-x-6 gap-y-2 border-t pt-4">
        {[1, 2, 3].map((i) => (
          <Skeleton key={i} className="h-5 w-32" />
        ))}
      </div>
    </div>
  )
}

